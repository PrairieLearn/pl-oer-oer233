from math import floor
from functools import reduce
import random, chevron, os

def generate(data):

    def repeat_string(str, n):
        rstr = ''
        for _ in range(n):
            rstr += str
        return rstr

    def round_up(num, size):
        return floor((num + size - 1) / size) * size

    class Type:
        def __init__(self, name, size, alignment_size, compound=False, array=False):
            self.name = name
            self.size = size
            self.alignment_size = alignment_size
            self.is_compound_type = compound
            self.is_array_type = array

        def align_to_size(self, num):
            return round_up(num, self.size)

    class TypeArray:
        def __init__(self, name, num_dimensions, start_address, types):
            self.name = name
            self.num_dimensions = num_dimensions
            self.element_type = random.choice(types)
            self.element_size = self.element_type.size
            self.alignment_size = self.element_type.alignment_size
            self.is_compound_type = False
            self.is_array_type = True
            self.code = self.element_type.name + " " + name
            self.dimension_sizes = []
            self.start_address = start_address

            for i in range(num_dimensions):
                dimension_size = random.randint(4, 9) * 16
                self.code += '[{:d}]'.format(dimension_size) 
                self.dimension_sizes.append(dimension_size)
            
            self.code += '; // starts at address 0x{:x}\n'.format(start_address)

            # only correct for 1D arrays, but only used for those too
            self.ptr_code = '{0} * {1} = ({0}*) 0x{2:x};\n'.format(self.element_type.name, name, start_address)
        
            self.size = self.element_size * reduce(lambda a, b: a * b, self.dimension_sizes)

            # this is used for calculating offsets
            self._dimension_multipliers = [1 for i in range(num_dimensions)]
            for i in range(num_dimensions - 2, -1, -1):
                self._dimension_multipliers[i] = self._dimension_multipliers[i + 1] * self.dimension_sizes[i + 1]

        def offset(self, index):
            multipliers = self._dimension_multipliers
            offsets = [multipliers[i] * index[i] for i in range(self.num_dimensions)]
            return reduce(lambda a, b: a + b, offsets) * self.element_size

        def address(self, index):
            return self.start_address + self.offset(index)

    
    char_type = Type('char', 1, 1)
    short_type = Type('short', 2, 2)
    int_type = Type('int', 4, 4)
    double_type = Type('double', 8, 8)
    basic_types = [char_type, short_type, int_type, double_type]
    
    # generates code for a C struct
    # rand is an RNG to use for element types
    # name is a name for the struct
    # num_elements is the number of elements to put
    # types is an array of valid types for elements
    # elements are named a, b, c, etc.
    class TypeStruct:
        def __init__(self, name, num_elements, types):
            self.name = name
            self.num_elements = num_elements
            self.is_compound_type = True
            self.is_array_type = False
            self.code = 'typedef struct {\n'
            self.offsets = {}
            self.alignment_size = 0 # needed for struct padding
            
            cur_offset = 0

            for i in range(num_elements):
                element_name = ['a', 'b', 'c', 'd', 'e', 'f', 'g'][i]
                element_type = random.choice(types)
                # TODO: support arrays as struct elements
                if (element_type.alignment_size > self.alignment_size):
                    self.alignment_size = element_type.alignment_size

                # ensure elements are properly aligned
                cur_offset = element_type.align_to_size(cur_offset)

                # build struct description
                self.code += '\t{} {};\n'.format(element_type.name, element_name)
                self.offsets[element_name] = cur_offset
                cur_offset += element_type.size

            self.size = round_up(cur_offset, self.alignment_size)
            self.code += '}} {};\n'.format(name)

        def random_field(self):
            # dict_keys not subscriptable, list() it first
            return random.choice(list(self.offsets.keys()))


    #################################
    #### Code generation classes ####
    #################################

    #   generates a loop template and fills it in
    #   num_loops is the number of nested loops
    #   params is the list of parameters to fill into template
    #     termination condition and increment, as well as the innermost loop body
    #   the client code is responsible for properly indenting the body
    #   returns the generated code 

    def generate_loops(num_loops, params):
        pi = 0
        loop_str = ''

        for i in range(num_loops):
            indent_str = repeat_string('\t', i)
            loop_var = ['i', 'j', 'k', 'l'][i]
            loop_str += '{0}for (int {1} = {2}; {1} {3}; {1}{4}) {{\n'.format(indent_str, loop_var, params[pi], params[pi + 1], params[pi + 2])
            pi += 3

        loop_str += params[pi]
        for i in range(num_loops - 1, -1, -1):
            indent_str = repeat_string('\t', i)
            loop_str += indent_str + '}\n'
        return loop_str

    # used in code
    operators = ['+', '-', '*', '/']



    # generates code for a loop or loops over an array of arbitrary dimension
    # rand is an RNG to use in generation
    # arrays are the arrays to use:
    # - the maximum dimensions of any array is the number of nested loops
    # - first array is used as destination
    # - others arrays used as sources in given order
    # use_complex_loops enables random starting positions and non-unit strides
    # use_compound_operators enables +=, etc.
    # this does NOT generate the code for any array or type definitions

    class TypeArrayLoop:
        def __init__(self, arrays, use_compound_operators, use_complex_loops):
            max_array = max(arrays, key=lambda a: a.num_dimensions)
            self._num_dimensions = max_array.num_dimensions

            self._loop_data = []
            for i in range(self._num_dimensions):
                start, stop, end = None, None, None
                if (use_complex_loops):
                    start = random.randint(0, 7)
                    step = random.randint(1, 4)
                else:
                    start = 0
                    step = 1
                end = start + 48
                # reverse_loops

                if (use_complex_loops and bool(random.getrandbits(1))):
                    start, end = end, start
                    step *= -1

                self._loop_data.append([start, end, step])

            indent_str = repeat_string('\t', self._num_dimensions)
            dest_access = self._generate_access(arrays[0])
            loop_body = indent_str + dest_access[0] + ' '
            if (use_compound_operators):
                loop_body += random.choice(operators)
            loop_body += '= '

            # this is a list of (array, field) tuples
            self._accesses = []
            if (use_compound_operators):
                self._accesses.append(dest_access[1])
            loop_body += "{:d}".format(random.randint(2, 8))

            for i in range(1, len(arrays)):
                access = self._generate_access(arrays[i])
                operator = random.choice(operators)
                loop_body += ' {} {}'.format(operator, access[0])
                self._accesses.append(access[1])
            
            # ensure the write appears at the end
            loop_body += ';\n'
            self._accesses.append(dest_access[1])

            params = []
            for i in range(self._num_dimensions):
                loop_data = self._loop_data[i]
                params.append(loop_data[0])
                if (loop_data[2] > 0):
                    params.append('< ' + str(loop_data[1]))
                    
                    if (loop_data[2] == 1):
                        params.append('++')
                    else:
                        params.append(' += ' + str(loop_data[2]))
                
                else:

                    params.append('> ' + str(loop_data[1]))
                    if (loop_data[2] == -1):
                        params.append('--')
                    else:
                        params.append(' -= ' + str(-loop_data[2]))

            params.append(loop_body)
            self.code = generate_loops(self._num_dimensions, params)

        def _generate_access(self, array):
            access_str = array.name
            index_order = [i for i in range(array.num_dimensions)]
            random.shuffle(index_order)
            for i in index_order:
                access_str += ['[i]', '[j]', '[k]', '[l]'][i]
            element_type = array.element_type
            field = None
            if (element_type.is_compound_type):
                field = element_type.random_field()
                access_str += '.' + field

            access_info = [array, index_order, field]
            return [access_str, access_info]

        def get_accesses(self, num_accesses):
            accesses = []
            indices = [x[0] for x in self._loop_data]

            for i in range(0, num_accesses, len(self._accesses)):
                # FIXME: can go over the bounds of the outer loop
                for access in self._accesses:
                    order = [indices[x] for x in access[1]]
                    address = access[0].address(order)
                    element_type = access[0].element_type
                    if (element_type.is_compound_type):
                        address += element_type.offsets[access[2]]
                    accesses.append(address)
            
                for j in range(len(indices) - 1, -1, -1):
                    indices[j] += self._loop_data[j][2]
                    out_of_bounds = (indices[j] >= self._loop_data[j][1]) if (self._loop_data[j][2] > 0) else (indices[j] <= self._loop_data[j][1])
                    if (out_of_bounds):
                        indices[j] = self._loop_data[j][0]
                        # continue onto next iteration to increment outer index
                    else:
                        # no further incrmeents needed
                        break
            return accesses

    
    # level is a bitmask determining question characteristics:
    # - bit 0 is 1 if non-unit strides and non-zero starts are allowed
    # - bits 1-2 are 00 for one array
    #                01 for one array with compound operators  (and 50% when 00)
    #                10 for two arrays
    #                11 for three arrays
    # - bits 3-4 are 00 for 1D array of normal type
    #                01 for pointer to normal type  (and 50% when 00)
    #                10 for 2D array of normal type
    #                11 for 1D array of structs


    level = data["params"]["_level"]

    num_bits = (level >> 1) & 3
    num_arrays = num_bits + (1 if num_bits == 0 else 0)
    use_compount_operators = (num_bits == 1) or ((num_bits == 0) and bool(random.getrandbits(1)))
    use_complex_loops = (level & 1) == 1
    loop_type = level >> 3
    name_prefixes = None
    if (loop_type == 0 and bool(random.getrandbits(1))):
        loop_type = 1

    num_dimensions = 2 if (loop_type == 2) else 1
    name_prefixes = ['foo', 'bar', 'baz']

    if (loop_type != 3):
        types = [basic_types for i in range(num_arrays)]
    else:
        types = []
        for i in range(num_arrays):
            struct = TypeStruct(name_prefixes[i] + '_t', random.randint(3, 4), basic_types)
            types.append([struct])
    
    suffix = '_ptr' if loop_type == 1 else '_arr'
    arrays = []
    start_address = 0x10010000
    for i in range(num_arrays):
        name = name_prefixes[i] + suffix
        array = TypeArray(name, num_dimensions, start_address, types[i])
        arrays.append(array)
        start_address += 0x10000
    loop = TypeArrayLoop(arrays, use_compount_operators, use_complex_loops)

    code = ''
    if (loop_type == 3):
        for i in range(num_arrays):
            code += types[i][0].code + '\n'
    
    for i in range(num_arrays):
        if (loop_type != 1):
            code += arrays[i].code
        else:
            code += arrays[i].ptr_code
    code += '\n' + loop.code

    num_accesses = 8

    with open(os.path.join(data["options"]["server_files_course_path"], "address_sequence_template", "question.html")) as f:
        data["params"]["question"] = chevron.render(f, {'code': code})
    
    data["params"]["num_accesses"] = num_accesses

    for i, x in enumerate(loop.get_accesses(num_accesses)):
        data["correct_answers"]["addr" + str(i)] = x
        data["correct_answers"]["hex_addr" + str(i)] = "{:x}".format(x)

#   Make sure answers are given in terms of hex characters    
def parse(data):

    valid = set("0123456789abcdefABCDEF ")

    num_accesses = 8

    def checkHex(s):
        return set(s) <= valid

    fields = ["hex_addr" + str(i) for i in range(num_accesses)]

    for field in fields:
        # only if no other errors have occurred
        if field not in data["format_errors"]:
            if checkHex(data["submitted_answers"][field]) == False:
                data["format_errors"][field] = "Contains non-hex characters"

