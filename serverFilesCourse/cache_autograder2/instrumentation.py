from clang.cindex import CursorKind, TranslationUnit
from re import search

class Instrumentor:
    def __init__(self, base_name, config):
        self.BASE_NAME = base_name
        self.function_count = 0
        self.functions = []
        self.headers = []
        self.functionName = ''
        self.config = config
        self.warnings = []

    def instrument_function(self, codeFile, definitionFile, suffix):
        tu, content = self.__getTranslationUnitFromFileName(codeFile)
        tu, content = self.__preprocessForInstrumentation(tu, content, definitionFile, suffix)

        newFunctionName = self.config["functionName"] + suffix
        # rename function and add simulator argument
        tu, content =  self.__renameFunction(tu, content, self.config["functionName"], newFunctionName)
        self.functionName = newFunctionName
        # expand Unary and Compund Operators
        tu, content = self.__expandUnaryAndCompoundOperators(tu, content)

        # iterative instrumentation
        modified = True
        while(modified):
            cursor = self.__findFunction(tu, newFunctionName)
            tu, content, modified = self.__instrument(cursor, content)

        self.tu = tu
        self.content = content
        return content

    def getHeaders(self):
        return self.headers

    def getFunctions(self):
        return self.functions

    def getWarnings(self):
        return self.warnings

    def getFunctionInfo(self):
        func = self.__findFunction(self.tu, self.functionName)
        returnType = func.result_type.spelling
        argumentList = self.__getArguments(func, self.content)
        globalDeclarations, globalNames = self.__getGlobalDeclarations(self.tu, self.content)
        header = self.__getFunctionHeader()
        return returnType, argumentList, globalDeclarations, globalNames, header

    def removeGlobals(self, definitionFile):
        tu, content = self.__getTranslationUnitFromFileName(definitionFile)
        globaldecls = []
        for c in tu.cursor.get_children():
            if c.kind == CursorKind.VAR_DECL:
                globaldecls.append(c)

        globaldecls.reverse()
        for c in globaldecls:
            self.__eraseCodeWithSemiColon(content, c.extent)
        tu, content = self.__renewTranslationUnit(tu, content)
        return content

    def __preprocessForInstrumentation(self, tu, content, includeFile, suffix):
        self.variableNames = []
        if includeFile is None:
            newContent = []
        else:
            f = open(includeFile)
            newContent = f.read().split('\n')

        for l in content:
            if l == '':
                None
            elif search(r'# *include', l):
                if includeFile.split('/')[-1] not in l:
                    self.warnings.append(l + " not allowed for security\n")
            elif "extern" in l:
                self.warnings.append(l + " not allowed for security\n")
            else:
                newContent.append(l)

        tu, content = self.__renewTranslationUnit(tu, newContent)
        tu, content = self.__separateGlobals(tu, content)
        tu, content, globalNames = self.__renameGlobals(tu, content, suffix)

        if "variables" in self.config.keys():
            for name in self.config["variables"].keys():
                if name in globalNames:
                    self.variableNames.append(name + suffix)
                else:
                    exit('fixed variable location is only supported for global variables: please remove ' + name + ' from variables' )

        if self.config["prefetch_supported"] and "variables" in self.config.keys():
            content = ['void builtin_prefetch(unsigned long addr);'] + content
            for name in self.variableNames:
                content = ['extern unsigned long ' + name +'AddressOffset;'] + content
            tu, content = self.__renewTranslationUnit(tu, content)
            tu, content = self.__modifyPrefetchFunction(tu, content, suffix)

        return tu, content

    def __expandUnaryAndCompoundOperators(self, tu, content):
        cursors = []
        for operation in tu.cursor.walk_preorder():
            if operation.kind in [CursorKind.UNARY_OPERATOR, CursorKind.COMPOUND_ASSIGNMENT_OPERATOR]:
                for operators in operation.walk_preorder():
                    if operators.kind in [CursorKind.MEMBER_REF_EXPR, CursorKind.ARRAY_SUBSCRIPT_EXPR]:
                        cursors.append(operation)
                        break

        cursors.reverse()
        for c in cursors:
            if c.kind == CursorKind.UNARY_OPERATOR:
                for op in c.get_children():
                    operand = self.__getTextFromNode(op, content)
                operation = self.__getTextFromNode(c, content).replace(operand, '').strip()
                if operation in ['++', '--']:
                    newLine = operand + ' = ' + operand + ' ' + operation[0] + ' 1'
                    content = self.__eraseCode(content, c.extent)
                    content = self.__addCode(content, newLine, c.extent.start)

            elif c.kind == CursorKind.COMPOUND_ASSIGNMENT_OPERATOR:
                operands = []
                for op in c.get_children():
                    operands.append(self.__getTextFromNode(op, content))
                operation = self.__getTextFromNode(c, content)
                for op in operands:
                    operation = operation.replace(op, '')
                operation = operation.strip()[0]
                newLine = operands[0] + ' = ' + operands[0] + ' ' + operation + ' (' + operands[1] + ')'
                content = self.__eraseCode(content, c.extent)
                content = self.__addCode(content, newLine, c.extent.start)

        return self.__renewTranslationUnit(tu, content)

    def __instrument(self, cursor, content):
        # print(cursor.kind, self.__getTextFromNode(cursor,content))
        if cursor.kind == CursorKind.CALL_EXPR and self.BASE_NAME in cursor.spelling:
            return cursor.translation_unit, content, False

        if cursor.kind == CursorKind.CALL_EXPR and cursor.spelling == 'builtin_prefetch':
            return cursor.translation_unit, content, False

        elif cursor.kind == CursorKind.BINARY_OPERATOR:
            operands = []
            for op in cursor.get_children():
                operands.append(op)
            operation = self.__getTextFromLocationRange(operands[0].extent.end, operands[1].extent.start, content).strip()

            if operation == '=':
                tu, content, modified = self.__instrument(operands[1], content)
                if modified:
                    # testCompilation(content) # heavily use for debugging
                    return tu, content, modified
                else:
                    return self.__instrument_write(operands[0], content, cursor)

        elif cursor.kind in [CursorKind.ARRAY_SUBSCRIPT_EXPR, CursorKind.MEMBER_REF_EXPR]:
            funName = self.BASE_NAME + str(self.function_count)
            self.function_count = self.function_count + 1
            rettype = cursor.type
            newHeader = rettype.spelling + ' ' + funName + '(' + rettype.spelling + '* x' + ');'
            newFunction = self.__getReadFunction(newHeader, self.__getVariableNameFromNode(cursor, content))
            newNodeContent = funName + '(&(' + self.__getTextFromNode(cursor, content) + '))'
            content = self.__eraseCode(content, cursor.extent)
            content = self.__addCode(content, newNodeContent, cursor.extent.start)
            headerLoaction = self.__findHeaderLocation(cursor.translation_unit, )
            content = self.__addCodeAtPreviousLine(content, newHeader, headerLoaction)
            self.headers.append(newHeader)
            self.functions.append(newFunction)
            tu, content = self.__renewTranslationUnit(cursor.translation_unit, content)
            return tu, content, True

        for c in cursor.get_children():
            tu, content, modified = self.__instrument(c, content)
            if modified == True:
                return tu, content, True

        return cursor.translation_unit, content, False

    def __getReadFunction(self, header, name):
        newFunction = header[:-1] + '{\n'
        if name in self.variableNames:
            index = self.variableNames.index(name)

            newFunction = newFunction + '   simulator.access((1 << 30) * ' + str(index) + ' + ((unsigned long) x) - ' + name + 'AddressOffset);\n'
        else:
            newFunction = newFunction + '   simulator.access((unsigned long) x);\n'
        newFunction = newFunction + '   return *x;\n'
        newFunction = newFunction + '}\n'

        return newFunction

    def __instrument_write(self, cursor, content, operation):
        if cursor.kind in [CursorKind.ARRAY_SUBSCRIPT_EXPR, CursorKind.MEMBER_REF_EXPR]:
            funName = self.BASE_NAME + str(self.function_count)
            self.function_count = self.function_count + 1
            rettype = cursor.type
            newHeader = rettype.spelling + ' ' + funName + '(' + rettype.spelling + '* x, ' + rettype.spelling + ' y);'
            newFunction = self.__getWriteFunction(newHeader, self.__getVariableNameFromNode(cursor, content))
            for op in operation.get_children():
                op2 = op
            newNodeContent = funName + '(&(' + self.__getTextFromNode(cursor, content) + '), ' + self.__getTextFromNode(op2, content) + ')'
            content = self.__eraseCode(content, operation.extent)
            content = self.__addCode(content, newNodeContent, cursor.extent.start)
            headerLoaction = self.__findHeaderLocation(cursor.translation_unit)
            content = self.__addCodeAtPreviousLine(content, newHeader, headerLoaction)
            self.headers.append(newHeader)
            self.functions.append(newFunction)
            # testCompilation(content)
            tu, content = self.__renewTranslationUnit(cursor.translation_unit, content)
            return tu, content, True

        for c in cursor.get_children():
            tu, content, modified = self.__instrument_write(c, content)
            if modified == True:
                return tu, content, True

        return cursor.translation_unit, content, False

    def __getWriteFunction(self, header, name):
        newFunction = header[:-1] + '{\n'
        if name in self.variableNames:
            index = self.variableNames.index(name)
            newFunction = newFunction + '   simulator.access((1 << 30) * ' + str(index) + ' + ((unsigned long) x) - ' + name + 'AddressOffset);\n'
        else:
            newFunction = newFunction + '   simulator.access((unsigned long) x);\n'
        newFunction = newFunction + '   *x = y;\n'
        newFunction = newFunction + '   return *x;\n'
        newFunction = newFunction + '}\n'

        return newFunction

    def __findHeaderLocation(self, tu):
        f = self.__findFunction(tu, self.functionName)
        return f.extent.start

    def __renameFunction(self, tu, content, functionName, newFunctionName):
        cursor = self.__findFunction(tu, functionName)

        # rename function
        for i in range(cursor.extent.start.line - 1, cursor.extent.end.line):
            line = content[i]
            line = line.replace(functionName, newFunctionName, 1)
            if line != content[i]:
                content[i] = line
                break

        return self.__renewTranslationUnit(cursor.translation_unit, content)

    def __separateGlobals(self, tu, content):
        globaldecls = []
        modified = False
        for c in tu.cursor.get_children():
            if c.kind == CursorKind.VAR_DECL:
                globaldecls.append(c)

        for i in range(len(globaldecls) - 1):
            g1 = globaldecls[i]
            g2 = globaldecls[i + 1]

            g1text = self.__getTextFromNode(g1, content)
            g2text = self.__getTextFromNode(g2, content)

            if g1text in g2text:
                dataType = g1text[:g1text.find(g1.spelling)].replace('*', '').strip()
                g2text = g2text.replace(g1text, '')
                g2text = g2text[g2text.find(',')+1:].strip()
                newlines = g1text + ';\n' + dataType + ' ' + g2text
                content = self.__eraseCode(content, g2.extent)
                content = self.__addCode(content, newlines, g2.extent.start)
                modified = True
                break

        if modified:
            tu, content = self.__renewTranslationUnit(tu, content)
            return self.__separateGlobals(tu, content)

        return tu, content

    def __renameGlobals(self, tu, content, suffix):
        # find names of global variables
        globalNames = []
        for c in tu.cursor.get_children():
            if c.kind == CursorKind.VAR_DECL:
                globalNames.append(c.spelling)

        for g in globalNames:
            locations = []
            for c in tu.cursor.walk_preorder():
                if c.kind in [CursorKind.VAR_DECL, CursorKind.DECL_REF_EXPR, CursorKind.PARM_DECL]:
                    # Adding CursorKind.PARM_DECL is a very bad fix which works
                    if c.spelling == g:
                        locations.append(c)

            locations = self.__check_and_arrange_locations(locations, content);

            for l in locations:
                name = l.spelling
                newName = name + suffix

                if l.kind == CursorKind.VAR_DECL:
                    done = False
                    for c in l.get_children():
                        if c.kind == CursorKind.CALL_EXPR:
                            self.__eraseCode(content, c.extent)
                            self.__addCode(content, newName, c.extent.start)
                            done = True
                            break

                    if not done:
                        newtext = self.__getTextFromNode(l, content).replace(name, newName, 1)
                        content = self.__eraseCode(content, l.extent)
                        content = self.__addCode(content, newtext, l.extent.start)

                else:
                    newtext = self.__getTextFromNode(l, content).replace(name, newName, 1)
                    content = self.__eraseCode(content, l.extent)
                    content = self.__addCode(content, newtext, l.extent.start)

            tu, content = self.__renewTranslationUnit(tu, content)

        tu, content = self.__renewTranslationUnit(tu, content)

        return tu, content, globalNames

    def __check_and_arrange_locations(self, locations, content):
        new_locations = []
        for l in locations:
            start = (l.extent.start.line, l.extent.start.column)
            end = (l.extent.end.line, l.extent.end.column)
            new_locations.append([start, end, l])

        l = len(new_locations)
        for i in range(l):
            for j in range(l-i-1):
                start1 = new_locations[j][0]
                start2 = new_locations[j + 1][0]
                if (start1 > start2):
                    tempo = new_locations[j]
                    new_locations[j]= new_locations[j + 1]
                    new_locations[j + 1]= tempo

        locs = []
        for s in new_locations:
            locs.append(s[2])

        locs.reverse()
        return locs

    def __modifyPrefetchFunction(self, tu, content, suffix):
        calls = []
        for c in tu.cursor.walk_preorder():
            if c.kind == CursorKind.CALL_EXPR and c.spelling == 'builtin_prefetch':
                calls.append(c)

        calls.reverse()
        for call in calls:
            nodes = list(call.walk_preorder())
            argument = nodes[3]
            for n in nodes[4:]:
                if n.kind == CursorKind.DECL_REF_EXPR:
                    if n.spelling in self.variableNames:
                        index = self.variableNames.index(n.spelling)
                        newArg =  '(1 << 30) * ' + str(index) + ' + ((unsigned long)(' + self.__getTextFromNode(argument, content) + ')) - ' + n.spelling + 'AddressOffset'
                        content = self.__eraseCode(content, argument.extent)
                        content = self.__addCode(content, newArg, argument.extent.start)

        return tu, content

    def __getTranslationUnitFromFileName(self, filename):
        lines = self.__readFile(filename)
        mergedLines = self.__listToString(lines)
        tu = TranslationUnit.from_source(filename, unsaved_files=[(filename,mergedLines)])
        return tu, mergedLines.split('\n')

    def __readFile(self, fileName):
        file = open(fileName, 'r')
        lines = file.readlines()
        file.close()
        for i in range(len(lines)):
            lines[i] = lines[i].rstrip()
        return lines

    def __listToString(self, listOfStrings):
        combinedString = ''
        for line in listOfStrings:
            combinedString = combinedString + line + '\n'
        return combinedString

    def __renewTranslationUnit(self, tu, newContent):
        merged = self.__listToString(newContent)
        filename = tu.spelling
        tu = TranslationUnit.from_source(filename ,
                unsaved_files=[(filename, merged)])


        return tu, merged.split('\n')

    def __getTextFromNode(self, cursor, content):
        start = cursor.extent.start
        end = cursor.extent.end

        return self.__getTextFromLocationRange(start, end, content)

    def __getTextFromLocationRange(self, start, end, content):
        if (start.line == end.line):
            return content[start.line - 1][start.column - 1:end.column -1]
        else:
            text = ""
            for i in range(start.line - 1, end.line):
                if i == start.line - 1:
                    text = text + content[i][start.column-1:] + '\n'
                elif i == end.line - 1:
                    text = text + content[i][:end.column]
                else:
                    text = text + content[i] + '\n'

        return text

    def __eraseCode(self, content, extent):
        start = extent.start
        end = extent.end

        if start.line == end.line:
            i = start.line - 1
            content[i] = content[i][:(start.column - 1)] + content[i][end.column - 1:]
        else:
            for i in range(start.line - 1, end.line):
                if i == (start.line - 1):
                    content[i] = content[i][:start.column - 1]
                elif i == (end.line - 1):
                    content[i] = content[i][(end.column - 1):]
                else:
                    content[i] = ''
        return content

    def __eraseCodeWithSemiColon(self, content, extent):
        start = extent.start
        end = extent.end

        if start.line == end.line:
            i = start.line - 1
            content[i] = content[i][:(start.column - 1)] + content[i][end.column:]
        else:
            for i in range(start.line - 1, end.line):
                if i == (start.line - 1):
                    content[i] = content[i][:start.column]
                elif i == (end.line - 1):
                    content[i] = content[i][(end.column):]
                else:
                    content[i] = ''
        return content

    def __addCode(self, content, newStatements, location):
        i = location.line - 1
        j = location.column - 1
        content[i] = content[i][:j] + newStatements + content[i][j:]
        content = self.__listToString(content).split('\n')
        return content

    def __findFunction(self, tu, name):
        for child in tu.cursor.get_children():
            if child.kind == CursorKind.FUNCTION_DECL and child.spelling == name and child.is_definition() == True:
                return child

    def __addCodeAtPreviousLine(self, content, newStatements, location):
        i = location.line - 1
        content = content[:i] + [newStatements] + content[i:]
        content = self.__listToString(content).split('\n')
        return content

    def __getArguments(self, funcCursor, content):
        args = []
        for arg in funcCursor.get_arguments():
            argument = {}
            argument['name'] = arg.spelling
            argument['type'] = self.__getTextFromNode(arg, content)[:-len(argument['name'])]
            args.append(argument)
        return args

    def __getGlobalDeclarations(self, tu, content):
        globaldecls = []
        globalNames = []
        for c in tu.cursor.get_children():
            if c.kind == CursorKind.VAR_DECL:
                decl = self.__getTextFromNode(c, content).strip()
                if decl.startswith("extern"):
                    continue

                index = decl.find('=')
                if index != -1:
                    decl = decl[:decl.find('=')]
                globaldecls.append(decl.strip())
                globalNames.append(c.spelling)

        return globaldecls, globalNames

    def __getFunctionHeader(self):
        for child in self.tu.cursor.get_children():
            if child.kind == CursorKind.FUNCTION_DECL and child.spelling == self.functionName:
                if child.is_definition() == False:
                    return self.__getTextFromNode(child, self.content) + ';'
                else:
                    for c in child.get_children():
                        if c.kind == CursorKind.COMPOUND_STMT:
                            body = c
                            break;
                    return self.__getTextFromLocationRange(child.extent.start, body.extent.start, self.content) + ';'

    def __getVariableNameFromNode(self, cursor, content):
        for c in cursor.walk_preorder():
            if c.kind == CursorKind.DECL_REF_EXPR:
                if c.spelling in self.variableNames:
                    return c.spelling

        return None

    def __testCompilation(self, content):
        filename = 'compilationTest.cpp'
        objectFile = 'compilationTest.o'
        f = open(filename, 'w')
        f.write(listToString(content))
        f.close()

        try:
            p = Popen(["clang++", "--std=c++11",  "-c", filename, "-o", objectFile])
            retCode = p.wait()
            if retCode != 0:
                print(p.communicate()[1])
                exit()

            remove(filename)
            remove(objectFile)

        except Exception as e:
            print(e)
            exit()

    def __printContent(self, listOfStrings):
        for line in listOfStrings:
            print(line)
