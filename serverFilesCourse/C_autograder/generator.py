from sys import argv, stderr
from json import load
from codeProcessing import getFunctionInfo

def generateMain(questionFile, submissionFile, tests = None):
    testFile = 'test.json'

    if tests == None:
        try:
            with open(testFile, encoding="utf-8") as fp:
                tests = load(fp)
        except FileNotFoundError:
            return False, "tests.json not found"

    if tests["options"]["type"] == "Input/Output" and tests["options"]["generate main"] == True:
        functionName, returnType, argumentList, header, includes = getFunctionInfo(questionFile)

        ## Start writing main
        f = open("main.cpp", 'w')
        f.write('#include <stdio.h>\n')
        for line in includes:
            f.write(line + '\n')
        f.write('\n')

        ## adding headers for submission function
        f.write(header + '\n')
        f.write('\n\n')

        ## Just a helper
        arglist = '(  '  # Again important spaces to handle 0 argment case
        for arg in argumentList:
            arglist = arglist + arg['name'] + ', '
        arglist = arglist[:-2] + ')'

        ## main function starts here
        f.write("int main(){\n")
        for arg in argumentList:
            f.write("   " + arg['type'] + ' ' + arg['name'] + ";\n")
        f.write("   " + returnType + ' ' + 'result;')
        f.write('\n\n')

        f.write('   printf("{\\n");\n')
        for i in range(len(tests)):
            f.write('   printf("    \\"case' + str(i) + '\\": {\\n");\n')

            # Add variable declarations

            argnum = 0
            for arg in argumentList:
                f.write("   " + arg['name'] + " = " + printArgValue(arg, tests[i], argnum)  + ";\n")
                argnum = argnum + 1

            if returnType == 'void':  ## its not really handled later in code
                f.write("   " + functionName + arglist + ';\n')
            else:
                f.write("   " + 'result' + ' = ' + functionName + arglist + ';\n')

            f.write("   if (" + compareResult(tests[i], returnType) + '){\n')
            f.write('       printf("        \\"match\\": true\\n");\n' )
            f.write('   }\n')
            f.write('   else{\n')
            f.write('       printf("        \\"match\\": false\\n");\n' )
            f.write('   }\n')
            f.write('   printf("    },\\n");\n' )
            f.write("\n\n\n")

        f.write('   printf("    \\"cases\\": ' + str(len(tests)) + '\\n");\n' )
        f.write('   printf("}\\n");\n')
        f.write("   return 0;\n")
        f.write("}\n")

        f.close()

def printArgValue(arg, test, argnum):
    if arg['type'] == 'char *':
        if typeof(test['input'][argnum]) == list:
            return # Make a C Sting

    else:
        return str(test['input'][argnum])


def compareResult(test, returnType):
    if returnType == 'char *':
        if typeof(test['output']) == list:
            return "strcmp( <><>)"# Make a C Sting
    return "result == " + str(test['output'])
