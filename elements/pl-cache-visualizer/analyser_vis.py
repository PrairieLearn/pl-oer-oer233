from cachesim_vis import Cache, CacheConfig, CacheSimulator, is_power_of_2
import re
from fractions import Fraction
from math import ceil, floor, sqrt, fabs
from tinycc import TinyCC, InlineGenerator
from ctypes import c_int, c_uint, CFUNCTYPE
from subprocess import Popen, PIPE
from contextlib import contextmanager
gen = InlineGenerator()

# timeout helper functions
@gen.c_function(c_int)
def timeout_handler():
    '''
    longjmp(buf, 1);
    return 0;
    '''


# an accessor that allows the TypeWrapper to access the simulator and logs every access
class Accessor:
    simulator = None
    log = list()
    addrMap = dict()
    nameMap = dict()
    sizeMap = dict()
    dimMap = dict()
    timeout = 1500

    @gen.callable_function(c_int, c_uint, c_int, c_int)
    def access1(offset, varIdx, idx):
        address = Accessor.addrMap[varIdx] + offset
        varname = Accessor.nameMap[varIdx]
        hit, block_num = Accessor.simulator.access(address)
        LRU = Accessor.simulator.get_least_recently_used(address)
        Accessor.log.append({'address': address, 'hit': hit, 'name': varname, 'index': [idx], 'block_num': block_num, 'size': Accessor.sizeMap[varname], 'LRU': LRU})
        return 1

    @gen.callable_function(c_int, c_uint, c_int, c_int, c_int)
    def access2(offset, varIdx, idx1, idx2):
        address = Accessor.addrMap[varIdx] + offset
        varname = Accessor.nameMap[varIdx]
        hit, block_num = Accessor.simulator.access(address)
        LRU = Accessor.simulator.get_least_recently_used(address)
        Accessor.log.append({'address': address, 'hit': hit, 'name': varname, 'index': [idx1, idx2], 'block_num': block_num, 'size': Accessor.sizeMap[varname], 'LRU': LRU})
        return 1

    @gen.callable_function(c_int, c_uint, c_int, c_int, c_int, c_int)
    def access3(offset, varIdx, idx1, idx2, idx3):
        address = Accessor.addrMap[varIdx] + offset
        varname = Accessor.nameMap[varIdx]
        hit, block_num = Accessor.simulator.access(address)
        LRU = Accessor.simulator.get_least_recently_used(address)
        Accessor.log.append({'address': address, 'hit': hit, 'name': varname, 'index': [idx1, idx2, idx3], 'block_num': block_num, 'size': Accessor.sizeMap[varname], 'LRU': LRU})
        return 1

    @gen.callable_function(c_int, c_uint, c_int, c_int)
    def access_timeout1(offset, varIdx, idx):
        Accessor.access1(offset, varIdx, idx)
        if Accessor.simulator.get_accesses() >= Accessor.timeout:
            timeout_handler()
        return 1

    @gen.callable_function(c_int, c_uint, c_int, c_int, c_int)
    def access_timeout2(offset, varIdx, idx1, idx2):
        Accessor.access2(offset, varIdx, idx1, idx2)
        if Accessor.simulator.get_accesses() >= Accessor.timeout:
            timeout_handler()
        return 1

    @gen.callable_function(c_int, c_uint, c_int, c_int, c_int, c_int)
    def access_timeout3(offset, varIdx, idx1, idx2, idx3):
        Accessor.access3(offset, varIdx, idx1, idx2, idx3)
        if Accessor.simulator.get_accesses() >= Accessor.timeout:
            timeout_handler()
        return 1

    @staticmethod
    def reset(simulator):
        Accessor.simulator = simulator
        Accessor.log = list()
        Accessor.addrMap = dict()
        Accessor.nameMap = dict()

    @staticmethod
    def clear_log():
        Accessor.log = list()

    @staticmethod
    def get_log():
        return tuple(Accessor.log)


# types wrapper to present C data types in Python
class TypeWrapper:
    def __init__(self, varname, size, address, dimensions):
        self.__size = int(size)
        # make sure address is correctly converted to integer
        self.__address = address if isinstance(address, int) else int(address, 16)
        # use tuple to prevent unintentional changes of dimensions
        self.__dimensions = tuple(dimensions)
        self.__varname = varname

    def get_varname(self):
        return self.__varname

    def get_base_address(self):
        return self.__address

    def get_dimensions(self):
        return self.__dimensions

    def get_size(self):
        return self.__size


class ArrayWrapper(TypeWrapper):
    def __init__(self, varname, type, address, dimensions):
        super().__init__(varname, type, address, dimensions)

    def get_address(self, index):
        dimensions = self.get_dimensions()
        address = self.get_base_address()
        size = self.get_size()
        offset = 0
        for i, num in enumerate(dimensions):
            offset = offset * num + index[i]
        return address + offset * size

    def check_element_in_cache(self, index):
        return Accessor.simulator.check_block_in_cache(self.get_address(index))


class Analyser:
    def __init__(self, size, block_size, set_associativity, address_length):
        if address_length > 32 or not (is_power_of_2(size) and is_power_of_2(size // block_size //set_associativity)):
            raise Exception("Cache Config Invalid")
        self.__cache_config = CacheConfig(
            size, block_size, set_associativity, address_length)
        self.__cache = Cache(self.__cache_config)
        self.simulator = CacheSimulator(self.__cache)
        Accessor.reset(self.simulator)

    def reset(self):
        self.__cache = Cache(self.__cache_config)
        self.simulator = CacheSimulator(self.__cache)
        Accessor.reset(self.simulator)

    def get_log(self, varname=None):
        if varname:
            log = Accessor.get_log()
            return [elem for elem in log if elem['varname'] == varname]
        return Accessor.get_log()

    def clear_log(self):
        return Accessor.clear_log()

    def get_num_accesses(self, varname=None):
        if varname:
            log = Accessor.get_log()
            accesses = 0
            for elem in log:
                if elem['varname'] == varname:
                    accesses += 1
            return accesses
        return self.simulator.get_accesses()

    def get_num_hits(self, varname=None):
        if varname:
            log = Accessor.get_log()
            hits = 0
            for elem in log:
                if elem['varname'] == varname and elem['hit'] == True:
                    hits += 1
            return hits
        return self.simulator.get_hits()

    def get_num_misses(self, varname=None):
        if varname:
            log = Accessor.get_log()
            misses = 0
            for elem in log:
                if elem['varname'] == varname and elem['hit'] == False:
                    misses += 1
            return misses
        return self.simulator.get_accesses() - self.simulator.get_hits()

    # This returns a Fraction that is close to the decimal miss rate and has denominator at most max_denominator
    def get_approximate_miss_rate(self, varname=None, max_denominator=32):
        misses = self.get_num_misses(varname)
        accesses = self.get_num_accesses(varname)
        return Fraction(misses, accesses).limit_denominator(max_denominator)

    def __get_operands(self, expr):
        operands = list()
        for match in re.finditer(r'\*=|\+=|\-=|\/=|\%=|<<=|>>=|\|=|\^=|&=', expr):
            left = match.span()[0] - 1
            right = match.span()[1]
            # go left
            stack = list()
            left_operand = ""
            while left >= 0:
                if (expr[left] == '(' or expr[left] == ',' or expr[left] == ';') and len(stack) == 0:
                    break
                left_operand = expr[left] + left_operand
                if expr[left] == ')' or expr[left] == ']':
                    stack.append('')
                elif expr[left] == '(' or expr[left] == '[':
                    stack.pop()
                left -= 1
            # go right
            stack = list()
            right_operand = ""
            while right < len(expr):
                if (expr[right] == ')' or expr[right] == ',' or expr[right] == ';') and len(stack) == 0:
                    break
                right_operand = right_operand + expr[right]
                if expr[right] == '(' or expr[right] == '[':
                    stack.append('')
                elif expr[right] == ')' or expr[right] == ']':
                    stack.pop()
                right += 1
            operands.append((left_operand.strip(), right_operand.strip(), match.group()))
        return operands

    def __get_subexpr(self, expr, start):
        idx = start
        stack = list()
        subexpr = ""
        while idx < len(expr):
            if (expr[idx] == ')' or expr[idx] == ',' or expr[idx] == ';') and len(stack) == 0:
                break
            subexpr = subexpr + expr[idx]
            if expr[idx] == '(' or expr[idx] == '[':
                stack.append('')
            elif expr[idx] == ')' or expr[idx] == ']':
                stack.pop()
            idx += 1
        return subexpr.strip()

    def __get_var_chunk(self, expr, name):
        words = list()
        for match in re.finditer(r'\b' + name + r'\b', expr):
            word = match.group()
            left = match.span()[0]
            right = match.span()[1]
            stack = list()
            while right < len(expr):
                if expr[right] != '[' and expr[right] != '.' and not expr[right].isalpha() and len(stack) == 0:
                    break
                word = word + expr[right]
                if expr[right] == '[':
                    stack.append('')
                elif expr[right] == ']':
                    stack.pop()
                right += 1
            words.append([word, left])
        return words

    def __get_indices(self, expr):
        indices = list()
        stack = list()
        idx = 0
        word = ""
        while idx < len(expr):
            if expr[idx] == ']':
                stack.pop()
                if len(stack) == 0:
                    indices.append("(" + word + ")")
                    word = ""
            if len(stack) != 0:
                word = word + expr[idx]
            if expr[idx] == '[':
                stack.append('')
            idx += 1
        return indices

    def __patch_snippet(self, c_code, varlist):
        if re.search(r'\bmain\b', c_code):
            return c_code
        code_modified = c_code.splitlines()
        for idx, line in enumerate(code_modified):
            if re.search(r'(int|short|char|long|double|float|unsigned|const|void) ', line):
                for name in varlist:
                    if re.search(r'\b' + name + r'\b.', line):
                        code_modified[idx-1] += "\nint main(){\n"
                        code = '\n'.join(code_modified)
                        code += "\nreturn 0;\n}"
                        return code
        return c_code

    def patch_code(self, c_code, varlist):
        code_modified = c_code.splitlines()
        # remove all comments
        code_modified[:] = [line[:line.find("//")] if line.find(
            "//") != -1 else line for line in code_modified]
        # remove all indentations
        code_modified[:] = [line.strip() for line in code_modified]
        # remove unnecessary endlines
        code_modified[:] = [
            line + '\n' if line.find("#") != -1 else line for line in code_modified]
        code_modified = ''.join(code_modified)
        # remove all extra spaces
        code_modified = re.sub(r' +', r' ', code_modified)
        # add endlines after {}();
        code_modified = re.sub(r'} ;', r'};', code_modified)
        code_modified = re.sub(r'}(?=[^\;])', r'}\n', code_modified)
        code_modified = re.sub(r';', r';\n', code_modified)
        code_modified = re.sub(r'{', r'{\n', code_modified)
        code_modified = re.sub(r'}', r'\n}', code_modified)
        code_modified = re.sub(r'\) ?(?=\w|\()', r')\n', code_modified)
        # remove spaces around ++/--
        code_modified = re.sub(r' *\+\+ *', r'++', code_modified)
        code_modified = re.sub(r' *\-\- *', r'--', code_modified)
        # patch main() function for code snippet
        code_modified = self.__patch_snippet(code_modified, varlist)
        # remove extra spaces
        code_modified = re.sub(r'\n+', r'\n', code_modified)

        # re-write compound assignment operators
        code_modified = code_modified.splitlines()
        for name in varlist:
            for idx, expr in enumerate(code_modified):
                if re.search(r'\b' + name + r'\b.*(?=(\*=|\+=|\-=|\/=|\%=|<<=|>>=|\|=|\^=|&=))', expr):
                    operands = self.__get_operands(expr)
                    for op in operands:
                        lft = op[0]
                        rht = op[1]
                        opt = op[2]
                        code_modified[idx] = code_modified[idx].replace(
                            rht, '%s %s (%s)' % (lft, opt[0], rht))
                        code_modified[idx] = code_modified[idx].replace(
                            opt, '=')

        # patch accesses
        patch_def = ""
        expr_def = ""
        def_cnt = 0
        # write accesses
        for idx, expr in enumerate(code_modified):
            for varIdx, name in enumerate(varlist):
                if re.search(r'(int|short|char|long|double|float|unsigned|const|void) ', expr):
                    if not re.search(r'\( *(int|short|char|long|double|float|unsigned|void)', expr):
                        continue
                if re.search(r'\b' + name + r'\b', expr):
                    words = self.__get_var_chunk(expr, name)
                    for word in words:
                        start = word[1]
                        end = word[1] + len(word[0])
                        if expr[end:end + 2].find('=') > -1 and not re.search(r'<=|>=|==|!=', expr[end:end + 2]):
                            # get function suffix according to dim
                            dim = Accessor.dimMap[name]
                            dim = len(dim)  # if dim != 0 else ''
                            indices = word[0].replace(name, '').strip()
                            indices = ', '.join(self.__get_indices(indices))
                            indices = indices if indices != '' else '0'

                            subexpr = self.__get_subexpr(expr, start)

                            _access = '_patch_%d' % (def_cnt)
                            repl = '(%s, %s, _expr_%s)' % (
                                subexpr, _access, def_cnt)

                            patch_def += "#define _patch_%d access%s((unsigned)&%s - (unsigned)&%s, %d, %s)\n" % (
                                def_cnt, dim, word[0], name, varIdx, indices)
                            expr_def += '#define _expr_%s %s\n' % (
                                def_cnt, word[0])
                            def_cnt += 1

                            code_modified[idx] = code_modified[idx].replace(
                                subexpr, repl)
                        continue

        # read accesses
        for idx, expr in enumerate(code_modified):
            repl_list = list()
            for varIdx, name in enumerate(varlist):
                if re.search(r'(int|short|char|long|double|float|unsigned|const|void) ', expr):
                    if not re.search(r'\( *(int|short|char|long|double|float|unsigned|void)', expr):
                        continue
                if re.search(r'\b' + name + r'\b', expr):
                    words = self.__get_var_chunk(expr, name)
                    for word in words:
                        start = word[1]
                        end = word[1] + len(word[0])
                        if expr[end:end + 2].find('=') > -1 and not re.search(r'<=|>=|==|!=', expr[end:end + 2]):
                            continue
                        # get function suffix according to dim
                        dim = Accessor.dimMap[name]
                        dim = len(dim)  # if dim != 0 else ''
                        indices = word[0].replace(name, '').strip()
                        indices = ', '.join(self.__get_indices(indices))
                        indices = indices if indices != '' else '0'
                        # handle ++/--
                        if expr[end:end + 2].find('++') > -1 or expr[end:end + 2].find('--') > -1:
                            repl = "_patch_%d" % (def_cnt)
                            repl = '(%s, %s, %s)' % (repl, repl, expr[start:end + 2])
                            repl_list.append([start, end + 2, repl, expr[start:end + 2]])
                        elif expr[start - 2:start].find('++') > -1 or expr[start - 2:start].find('--') > -1:
                            repl = "_patch_%d" % (def_cnt)
                            repl = '(%s, %s, %s)' % (repl, repl, expr[start - 2:end])
                            repl_list.append([start - 2, end, repl, expr[start - 2:end]])
                        else:
                            repl = '(_patch_%d, %s)' % (def_cnt, word[0])
                            repl_list.append([start, end, repl, word[0]])
                        patch_def += "#define _patch_%d access%s((unsigned)&%s - (unsigned)&%s, %d, %s)\n" % (
                                def_cnt, dim, word[0], name, varIdx, indices)
                        def_cnt += 1
            if repl_list == []:
                continue
            repl_list.sort()
            _new_expr = ""
            _last_idx = 0
            # reversely process nested accesses
            for i in range(len(repl_list) - 1, 0, -1):
                if repl_list[i][1] < repl_list[i - 1][1]:
                    repl_list[i - 1][2] = repl_list[i -1][2].replace(repl_list[i][3], repl_list[i][2])
            for i, repl in enumerate(repl_list):
                if i > 0 and repl_list[i][1] < repl_list[i - 1][1]:
                    continue
                _new_expr += expr[_last_idx:repl[0]] + repl[2]
                _last_idx = repl[1]
            _new_expr += expr[_last_idx:]
            code_modified[idx] = _new_expr

        code_modified = '\n'.join(code_modified)
        code_modified = patch_def + expr_def + code_modified
        return code_modified

    def __syntax_checker(self, c_code):
        code = c_code.splitlines()
        # #include is not allowed (except <math.h>)
        for line in code:
            if re.search(r'# *include', line):
                if line.find("math.h") == -1:
                    raise Exception('#include Not Allowed')
        # pointers are not allowed
        if c_code.find('->') > -1 or re.search(r'(int|short|char|long|double|float|unsigned|const|void) *\*', c_code):
            raise Exception('Pointers Not Allowed')
        # structs are not allowed
        if c_code.find('struct') > -1:
            raise Exception('Struct Not Allowed')

    def __runtime_checker(self, code):
        process = Popen(['python3', 'prechecker.py'], stdin=PIPE,
                        stderr=PIPE, stdout=PIPE, encoding='utf-8')
        _, stderr = process.communicate(input=code)
        process.stdin.close()
        if process.returncode != 0:
            if stderr.find("compile") > -1:
                raise Exception("Compile Error")
            else:
                raise Exception("Data Segment Too Large")

    def __create_variable_maps(self, addresses):
        addr_map = dict()
        name_map = dict()
        for idx, name in enumerate(addresses):
            addr_map[idx] = int(addresses[name], 16)
            name_map[idx] = name

        return addr_map, name_map

    def __get_var_type_dim(self, code, addresses):
        typeMap = dict()
        dimMap = dict()
        for name in addresses:
            for expr in code.splitlines():
                if not re.search(r'\b' + name + r'\b', expr):
                    continue
                match = re.search(
                    r'(int|short|char|long|double|float|unsigned|const|void) ', expr)
                if match and not re.search(r'\( *(int|short|char|long|double|float|unsigned|void)', expr):
                    typeMap[name] = match.group().strip()
                    vardef = self.__get_var_chunk(
                        expr, name)[0][0].replace(name, '')
                    if vardef.find('[') == -1:
                        vardef = '[1]'
                    dimMap[name] = vardef.strip()

        return typeMap, dimMap

    def runcode(self, c_code, addresses, safe_mode=False):
        # syntax check
        self.__syntax_checker(c_code)

        code = self.__patch_snippet(c_code, addresses)
        auto_code = "#include <setjmp.h>\njmp_buf buf;\n" + gen.code

        # prevent compile error
        if safe_mode:
            main_safe = '''
            void main_safe(){
            }
            '''
            self.__runtime_checker(main_safe + code)

        # get variable maps
        Accessor.addrMap, Accessor.nameMap = self.__create_variable_maps(addresses)

        # generate codes to get dimensions
        typeMap, dimMap = self.__get_var_type_dim(code, addresses)
        exprCnt = 0
        for var in typeMap:
            code += '''
            int sizeof_%s(){
                return sizeof(%s);
            }
            ''' % (var, typeMap[var])
            dims = self.__get_indices(dimMap[var])
            _temp_dims = list()
            for dim in dims:
                code += '''
                int c_eval_%d(){
                    return %s;
                }
                ''' % (exprCnt, dim)
                _temp_dims.append(
                    'state.get_symbol("c_eval_%d", CFUNCTYPE(c_int))' % exprCnt)
                exprCnt += 1
            dimMap[var] = _temp_dims

        # compile code
        state = TinyCC().create_state()
        state.add_option('-w')
        state.compile(auto_code + code)
        state.relocate()
        # bind state to the generator object
        # needed to resolve symbols from and to C
        gen.bind_state(state)

        # get varList
        varList = list()
        for var in typeMap:
            dim = list()
            for dimExpr in dimMap[var]:
                c_eval = eval(dimExpr)
                dim.append(c_eval())
            c_sizeof = state.get_symbol("sizeof_%s" % var, CFUNCTYPE(c_int))
            varList.append(eval('ArrayWrapper(var, c_sizeof(), addresses[var], dim)'))
            Accessor.dimMap[var] = dim
            Accessor.sizeMap[var] = varList[-1].get_size()

        # patch accesses
        code = self.patch_code(c_code, addresses)
        auto_code = gen.code

        # set timeout
        if safe_mode:
            if safe_mode != True:
                Accessor.timeout = safe_mode
            _code = re.sub(r'access[123]\(', 'access_timeout(', code)
            code = code.replace('access', 'access_timeout')
            main_safe = '''
            #include <setjmp.h>
            #include <signal.h>
            jmp_buf buf;
            int main();
            void SIGhandler(int sig){
                signal(sig, SIG_IGN);
                longjmp(buf, 1);
            }
            int main_safe(){
                signal(SIGSEGV, SIGhandler);
                signal(SIGALRM, SIGhandler);
                if ( ! setjmp(buf) ){
                    alarm(1);
                    main();
                }else{
                    return 1;
                }
                return 0;
            }
            '''
            access_timeout_patch = '''
            void access_timeout(int addr, int idx, ...){
                longjmp(buf, 1);
            }
            '''
            self.__runtime_checker(main_safe + access_timeout_patch + _code)
            auto_code = main_safe + auto_code
        else:
            auto_code = auto_code.replace('longjmp(buf, 1);', '')

        # re-compile code
        state = TinyCC().create_state()
        state.add_option('-w')
        state.compile(auto_code + code)
        state.relocate()
        # bind state to the generator object
        # needed to resolve symbols from and to C
        gen.bind_state(state)

        # run code
        main = state.get_symbol(
            "main" if not safe_mode else "main_safe", CFUNCTYPE(c_int))
        main()

        return varList
