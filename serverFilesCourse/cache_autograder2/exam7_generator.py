from sys import argv
import os.path
from os import mkdir, remove, path
from shutil import copyfile, SameFileError
from subprocess import Popen
import json
from instrumentation import Instrumentor
from clang.cindex import Config
from uuid import uuid4

def main():
    folderName, testFolder, configFile, questionFile, answerFile, definitionFile, regenerate = parse_arguments()
    basic_compilation_test(questionFile, answerFile)
    config, resultName, suffixes, initializerPrefixes = setup(folderName, testFolder, configFile, questionFile, answerFile, definitionFile)

    instrumentor = Instrumentor("cache_access", config);
    questionContent = instrumentor.instrument_function(questionFile, definitionFile, suffixes['question'])
    returnType, argumentList, globalDeclarations, globalNames, header = instrumentor.getFunctionInfo()
    answerContent = instrumentor.instrument_function(answerFile, definitionFile, suffixes['answer'])

    createInfoFile(folderName)
    createDefinitionFiles(folderName, testFolder, definitionFile, instrumentor)
    createInitializationFile(config, testFolder, definitionFile, globalDeclarations, globalNames, argumentList, initializerPrefixes, suffixes, returnType, resultName, regenerate)
    createInstrumentedQuestionAndAnswer(testFolder, questionContent, answerContent)
    createAccessFunctions1(config, testFolder, definitionFile, suffixes, instrumentor)
    createMainFile(config, testFolder, definitionFile, argumentList, initializerPrefixes, globalNames, suffixes, header, returnType, resultName, globalDeclarations)
    createServerFile(folderName, regenerate)
    createQuestionHtmlFile(folderName, config, regenerate)
    createGradingHooks(testFolder, regenerate)

def parse_arguments():
    if len(argv) not in [5, 6, 7]:
        print(len(argv))
        exit("usage: python3 exam7_generator <question folder name> <question config file> <question.cpp file> <answer.cpp file> [definition.h file] [Regerate Modifiable Files (Y or N)]")
    else:
        folderName = argv[1]
        configFile = argv[2]
        questionFile = argv[3]
        answerFile = argv[4]
        definitionFile = argv[5] if len(argv) >= 6 else None
        regenerate = argv[6] if len(argv) == 7 else 'Y'
        if regenerate == 'Y':
            regenerate = True
        else:
            regenerate = False
        testFolder = testFolder = folderName + '/tests'

    return folderName, testFolder, configFile, questionFile, answerFile, definitionFile, regenerate

def setup(folderName, testFolder, configFile, questionFile, answerFile, definitionFile):
    Config.set_library_file("/usr/lib/x86_64-linux-gnu/libclang-10.so.1")

    resultName = 'result'
    suffixes = {'question':'Question', 'answer':'Answer', 'submission':'Submission'}
    initializerPrefixes = ['make', 'copy', 'destroy']

    # read config
    f = open(configFile)
    config = json.load(f)
    f.close()

    # setup folder structure
    try:
        mkdir(folderName)
    except OSError as E:
        if E.errno != 17:
            exit(E)
    try:
        mkdir(testFolder)
    except OSError as E:
        if E.errno != 17:
            exit(E)

    try:
        copyfile(questionFile, folderName + "/question.cpp")
    except SameFileError:
        None

    try:
        copyfile(answerFile, folderName + "/answer.cpp")
    except SameFileError:
        None

    try:
        copyfile(configFile, testFolder + "/config.json")
    except SameFileError:
        None

    try:
        copyfile(definitionFile, folderName + "/definitions.h")
    except SameFileError:
        None

    try:
        copyfile(definitionFile, testFolder + "/definitions.h")
    except SameFileError:
        None

    f = open(questionFile)
    qFile = f.readlines()

    if config["prefetch_supported"]:
        qFile = ["void builtin_prefetch(const void *addr);\n"] + qFile
    qFile = ["int min(int, int);\n"] + qFile
    f = open(folderName + "/question_sub.cpp", 'w')
    for l in qFile:
        f.write(l)
    f.close()

    return config, resultName, suffixes, initializerPrefixes

def basic_compilation_test(questionFile, answerFile):
# check Question and Answer File for Compilation errors
    try:
        p = Popen(["clang++", "--std=c++11", "-c", questionFile, "-o", "questiontest.o"])
        retCode = p.wait()
        if retCode != 0:
            exit()

        p = Popen(["clang++", "--std=c++11", "-c", answerFile, "-o", "answertest.o"])
        retCode = p.wait()
        if retCode != 0:
            exit()

        remove("questiontest.o")
        remove("answertest.o")

    except Exception as e:
        print(e)
        exit()

def createDefinitionFiles(folderName, testFolder, definitionFile, instrumentor):
    if definitionFile != None:
        defcontent = instrumentor.removeGlobals(definitionFile)
        defFile = open(testFolder + '/definitionsWithoutGlobals.h', 'w')
        for l in defcontent:
          defFile.write(l + '\n')
        defFile.close()

def createInitializationFile(config, testFolder, definitionFile, globalDeclarations, globalNames, argumentList, initializerPrefixes, suffixes, returnType, resultName, regenerate):
    if regenerate == False:
        return

    initFileName = testFolder + "/initialization.cpp"
    if path.exists(initFileName):
        copyfile(initFileName, initFileName + ".backup")

    f = open(testFolder + "/initialization.cpp", 'w')
    if definitionFile != None:
        f.write('#include "definitionsWithoutGlobals.h"\n')

    # cache externs
    f.write('\n')
    for var in ["SIZE", "BSIZE", "ASSO", "PREFETCH_DELAY"]:
        f.write('extern unsigned int ' + var + ';\n')

    # Add externs
    f.write('\n')
    for suffix in suffixes.values():
        for decl in globalDeclarations:
            f.write('extern ' + decl.replace(suffixes['question'], suffix) + ';\n')

    # Add global initializers:
    f.write('\n')
    for g in globalNames:
        f.write('void init' + g.replace(suffixes['question'], '') + '(int caseNum){\n')
        f.write('   // initialize all three copies to the same values. \n')
        f.write('}\n\n')

    f.write('\n')
    for arg in argumentList:
        f.write(arg['type'] + ' ' + initializerPrefixes[0] + arg['name'] + '(int caseNum){\n\n}\n\n')
        f.write(arg['type'] + ' ' + initializerPrefixes[1] + arg['name'] + '(' + arg['type'] + ' ' + arg['name'] + '){\n\n}\n\n')
        f.write('void ' + initializerPrefixes[2] + arg['name'] + '(' + arg['type'] + ' ' + arg['name'] + '){\n\n}\n\n')
    comparefn = 'bool compare(  ' # the 2 spaces are important for cases when there are no arguments to compare function
    for arg in argumentList:
        for suffix in [suffixes['question'], suffixes['submission']]:
            comparefn = comparefn + arg['type'] + ' ' + arg['name'] + suffix + ', '
    if returnType == 'void':
        comparefn = comparefn[:-2]
    else:
        comparefn = comparefn + returnType + ' ' + resultName + suffixes['question'] + ', ' + returnType + ' ' + resultName + suffixes['submission']
    comparefn = comparefn + '){\n\n}\n\n'
    f.write(comparefn)

    f.write("int min(int x, int y){\n")
    f.write("    if (x < y)\n")
    f.write("        return x;\n")
    f.write("    else\n")
    f.write("        return y;\n")
    f.write("}\n")

    f.close()
    return comparefn

def createInstrumentedQuestionAndAnswer(testFolder, questionContent, answerContent):
    f = open(testFolder + "/instrumented_question.cpp", 'w')
    for l in questionContent:
        f.write(l + '\n')
    f.close()

    f = open(testFolder + "/instrumented_answer.cpp", 'w')
    for l in answerContent:
        f.write(l + '\n')
    f.close()

def createAccessFunctions1(config, testFolder, definitionFile, suffixes, instrumentor):
    f = open(testFolder + '/accessFunctions1.cpp', 'w')
    if definitionFile != None:
        f.write('#include "definitionsWithoutGlobals.h"\n')
    f.write('#include "cachesim.h"\n')
    f.write('\n')
    f.write('extern CacheSimulator simulator;\n')

    if "variables" in config.keys():
        for name in config["variables"].keys():
            for suffix in [suffixes["question"], suffixes["answer"]]:
                f.write('extern unsigned long ' + name + suffix +'AddressOffset;\n')
    f.write('\n')
    # adding access functions
    for fun in instrumentor.getFunctions():
        f.write(fun + '\n')
    f.close()

def createInfoFile(folderName):
    InfoFileName = folderName + "/info.json"
    if path.exists(InfoFileName):
        return

    f = open(folderName + "/info.json", 'w')
    f.write('{\n')
    f.write('   "uuid": "' + str(uuid4()) + '",\n')
    f.write('   "title": "Cache Optimization Question",\n')
    f.write('   "topic": "Cache",\n')
    f.write('   "type": "v3",\n')
    f.write('   "gradingMethod": "External",\n')
    f.write('   "externalGradingOptions": {\n')
    f.write('       "enabled": true,\n')
    f.write('       "image": "suleman23/ubuntu18-cs233:clang6",\n')
    f.write('       "serverFilesCourse": ["cache_autograder2/"],\n')
    f.write('       "timeout": 30,\n')
    f.write('       "entrypoint": "/grade/serverFilesCourse/cache_autograder2/run.sh"\n')
    f.write('   }\n')
    f.write('}\n')
    f.close();

def createMainFile(config, testFolder, definitionFile, argumentList, initializerPrefixes, globalNames, suffixes, header, returnType, resultName, globalDeclarations):
    f = open(testFolder + "/main.cpp", 'w')
    f.write('#include <stdio.h>\n')
    if definitionFile != None:
        f.write('#include "definitionsWithoutGlobals.h"\n')
    f.write('#include "cachesim.h"\n')

    # cache globals
    f.write('\n')
    for var in ["SIZE", "BSIZE", "ASSO", "PREFETCH_DELAY"]:
        f.write('unsigned int ' + var + ';\n')

    # Add externs
    f.write('\n')
    for suffix in suffixes.values():
        for decl in globalDeclarations:
            f.write('extern ' + decl.replace(suffixes['question'], suffix) + ';\n')

    # adding initialization function headers here
    f.write('\n')
    for arg in argumentList:
        f.write(arg['type'] + ' ' + initializerPrefixes[0] + arg['name'] + '(int caseNum);\n')
        f.write(arg['type'] + ' ' + initializerPrefixes[1] + arg['name'] + '(' + arg['type'] + ' ' + arg['name'] + ');\n')
        f.write('void ' + initializerPrefixes[2] + arg['name'] + '(' + arg['type'] + ' ' + arg['name'] + ');\n')

    # adding global initiaizaers
    for g in globalNames:
        f.write('void init' + g.replace(suffixes['question'], '') + '(int caseNum);\n')

    # adding compare function header
    comparefn = 'bool compare(  ' # the 2 spaces are important for cases when there are no arguments to compare function
    for arg in argumentList:
        for suffix in [suffixes['question'], suffixes['submission']]:
            comparefn = comparefn + arg['type'] + ' ' + arg['name'] + suffix + ', '
    if returnType == 'void':
        comparefn = comparefn[:-2]
    else:
        comparefn = comparefn + returnType + ' ' + resultName + suffixes['question'] + ', ' + returnType + ' ' + resultName + suffixes['submission']
    comparefn = comparefn + ');\n'
    f.write(comparefn)
    f.write('\n')

    # adding headers from instrumented functions
    answerHeader = header.replace(suffixes['question'], suffixes['answer'], 1)
    submissionHeader = header.replace(suffixes['question'], suffixes['submission'], 1)
    f.write(header + '\n')
    f.write(answerHeader + '\n')
    f.write(submissionHeader + '\n')
    f.write('\n\n')

    # Global Simulator And AddressOffsets Added
    f.write('CacheSimulator simulator;\n')
    if 'variables' in config.keys():
        for name in config['variables']:
            for suffix in suffixes.values():
                f.write('unsigned long ' + name + suffix + 'AddressOffset;\n')
    f.write('\n')

    # main function starts here
    f.write("int main(int argc, char *argv[]){\n")
    f.write('   sscanf(argv[1], "%d", &SIZE);\n')
    f.write('   sscanf(argv[2], "%d", &BSIZE);\n')
    f.write('   sscanf(argv[3], "%d", &ASSO);\n')
    f.write('   sscanf(argv[4], "%d", &PREFETCH_DELAY);\n\n')
    f.write('   printf("{\\n");\n')
    f.write("   for (int i = 0; i < " + str(config["cases"]) + "; i++){\n")
    f.write('       printf("    \\"case%d\\": {\\n",i);\n')
    f.write("       // initializations\n")
    for g in globalNames:
        f.write("       " + "init" + g.replace(suffixes['question'], '') + '(i);\n')
    for arg in argumentList:
        f.write("       " + arg['type'] + ' ' + arg['name'] + suffixes['question'] + " = " + initializerPrefixes[0] + arg['name'] + "(i);" + "\n")

    f.write("\n")
    f.write("       // copies for answer and submission\n")
    for arg in argumentList:
        for suffix in [suffixes['answer'], suffixes['submission']]:
            f.write("       " + arg['type'] + ' ' + arg['name'] + suffix + " = " + initializerPrefixes[1] + arg['name'] + "(" + arg['name'] + suffixes['question'] + ");" + "\n")

    f.write("\n")
    f.write("       // initializing simulator\n")
    f.write("       auto cache_config = CacheConfig(SIZE, BSIZE, ASSO, 64);\n")
    f.write("       auto cache = Cache(cache_config);\n")
    f.write("       simulator.initialize(&cache);\n")

    f.write("\n")
    if 'variables' in config.keys():
        for name in config['variables']:
            for suffix in suffixes.values():
                f.write("       " + name + suffix + 'AddressOffset = ((extract_index((unsigned long) ' + name + suffix + ', cache_config) * BSIZE) + extract_block_offset((unsigned long) ' + name + suffix + ', cache_config)) - ((' + str(config['variables'][name]['index']) + ' * BSIZE) + ' + str(config['variables'][name]['offset']) +');\n')

    f.write("       // Code Execution\n")
    for suffix in suffixes.values():
        arglist = '(  '  # Again important spaces to handle 0 argment case
        for arg in argumentList:
            arglist = arglist + arg['name'] + suffix + ', '
        arglist = arglist[:-2] + ')'
        if returnType == 'void':
            f.write("       " + config["functionName"] + suffix + arglist + ';\n')
        else:
            f.write("       " + returnType + ' ' + 'result' + suffix + ' = ' + config["functionName"] + suffix + arglist + ';\n')
        f.write('       printf("        \\"' + suffix + '\\": {\\n");\n' )
        f.write('       printf("            \\"Accesses\\": %lu,\\n", simulator.get_accesses());\n')
        f.write('       printf("            \\"Hits\\": %lu\\n", simulator.get_hits());\n')
        f.write('       printf("        },\\n");\n')
        f.write("       simulator.reset();\n")

    f.write("\n")
    f.write("       // Compare Results\n")
    f.write("       if (!compare(")
    comparefnargs = ''
    for arg in argumentList:
        for suffix in [suffixes['question'], suffixes['submission']]:
            comparefnargs = comparefnargs + arg['name'] + suffix + ', '
    if returnType == 'void':
        comparefnargs = comparefnargs[:-2]
    else:
        comparefnargs = comparefnargs + resultName + suffixes['question'] + ', ' + resultName + suffixes['submission']
    f.write(comparefnargs + ')){\n')
    f.write('           printf("        \\"match\\": false\\n");\n' )
    f.write('       }\n')
    f.write('       else{\n')
    f.write('           printf("        \\"match\\": true\\n");\n' )
    f.write('       }\n')
    f.write('       printf("    },\\n");\n' )

    f.write("\n")
    f.write("       // Calling destructors\n")
    for arg in argumentList:
        for suffix in suffixes.values():
            f.write("       " + initializerPrefixes[2] + arg['name'] + "(" + arg['name'] + suffix + ");\n")

    f.write("\n")

    f.write("   }\n")
    f.write('   printf("    \\"cases\\": ' + str(config['cases']) + '\\n");\n' )
    f.write('   printf("}\\n");\n')
    f.write("   return 0;\n")
    f.write("}\n")

    if config["prefetch_supported"]:
        f.write("\n")
        f.write("void builtin_prefetch(const void *addr){\n")
        f.write('   simulator.prefetch((unsigned long) addr, PREFETCH_DELAY);\n' )
        f.write("}\n")
        f.write("\n")
        f.write("void builtin_prefetch(unsigned long addr){\n")
        f.write('   simulator.prefetch(addr, PREFETCH_DELAY);\n' )
        f.write("}\n")

    f.close()

def createServerFile(folderName, regenerate):
    if regenerate == False:
        return

    serverfile = folderName + "/server.py"
    if path.exists(serverfile):
        copyfile(serverfile, serverfile + ".backup")

    f = open(serverfile, "w")
    f.write("import json\n")
    f.write("from random import randint\n")
    f.write("from math import log2\n")
    f.write("\n")
    f.write("def generate(data):\n")
    f.write("    f = open('tests/config.json')\n")
    f.write("    config = json.load(f)\n")
    f.write("    f.close()\n")
    f.write("\n")
    f.write("    data['params']['code'] = open('./question.cpp').read()\n")
    f.write("    data['params']['code_sub'] = open('./question_sub.cpp').read()\n")
    f.write("    data['params']['def'] = open('./definitions.h').read()\n")
    f.write("\n")
    f.write("    if 'cache_config' in config.keys():\n")
    f.write("        bsize = config['cache_config']['bsize']\n")
    f.write("        asso = config['cache_config']['asso']\n")
    f.write("        size = config['cache_config']['size']\n")
    f.write("    else:\n")
    f.write("        bsize = 32\n")
    f.write("        asso = 2\n")
    f.write("        size = 32768\n")
    f.write("\n")
    f.write("    data['params']['bsize'] = bsize\n")
    f.write("\n")
    f.write("    data['params']['asso'] = asso\n")
    f.write("    if asso == 1:\n")
    f.write("        data['params']['assoName'] = 'direct-mapped'\n")
    f.write("    else:\n")
    f.write("        data['params']['assoName'] = '$' + str(asso) + '$-way set associative'\n")
    f.write("\n")
    f.write("    data['params']['size'] = size\n")
    f.write("    if size >= 1024:\n")
    f.write("        data['params']['sizeName'] = str(size//1024) + 'KB'\n")
    f.write("    else:\n")
    f.write("        data['params']['sizeName'] = str(size) + 'B'\n")
    f.write("\n")
    f.write("    if 'prefetch_delay' in config.keys():\n")
    f.write("        data['params']['prefetch_delay'] = config['prefetch_delay']\n")
    f.write("    else:\n")
    f.write("        data['params']['prefetch_delay'] = 32\n")
    f.write("\n")
    f.write("    return data\n")
    f.close();

def createQuestionHtmlFile(folderName, config, regenerate):
    if regenerate == False:
        return

    htmlFile = folderName + "/question.html"
    if path.exists(htmlFile):
        copyfile(htmlFile, htmlFile + ".backup")

    f = open(htmlFile, "w")
    f.write('<style>\n')
    f.write('  table label > span.badge-danger { display: None; }\n')
    f.write('  table label > span.badge-success { display: None; }\n')
    f.write('</style>\n')
    f.write('\n')
    f.write('\n')
    f.write('<pl-question-panel>\n')
    f.write('\n')
    f.write('<p>In this question, you will analyze the following code snippet and identify the transformations that can be applied to improve the cache performance of the code. A few examples are provided <a href="https://cs233.github.io/cache_conscious_code_cheat_sheet.html">here</a>.</p>\n')
    f.write('<p>The system has a ${{params.sizeName}}$, {{params.assoName}} cache with ${{params.bsize}}B$ blocks.</p>\n')
    f.write('\n')
    if config["prefetch_supported"]:
        f.write('<p>Software pre-fetching is supported in the system. A cache miss incurs a penalty of approximately $100$ clock cycles.</p>\n')
        f.write('\n')
        f.write('<p>The signature for pre-fetch is: <br>\n')
        f.write('    <code>void builtin_prefetch(const void *addr)</code><br>\n')
        f.write('    where addr is the address of the memory to prefetch.\n')
        f.write('</p>\n')
        f.write('\n')
    else:
        f.write('<p>\n')
        f.write('  Prefecthing is not supported in the system.\n')
        f.write('</p>\n')
        f.write('\n')
    f.write('<p>Variable definitions (variables are initialized elsewhere):\n')
    f.write('<pl-code language="cpp">\n')
    f.write('{{params.def}}\n')
    f.write('</pl-code>\n')
    f.write('The given code snippet:\n')
    f.write('<pl-code language="cpp">\n')
    f.write('{{params.code}}\n')
    f.write('</pl-code></p>\n')
    f.write('\n')
    f.write('<p><b>PART(1): Choose the transformations that can optimize the cache performance.</b> Hand grading will consider the check boxes you selected, your written justification, and your code as a unit. If your justification and checkboxes do not align with each other and the code you submitted, we will not award partial credit.<b>[20% points]</b></p>\n')
    f.write('<pl-checkbox answers-name="checkbox" fixed-order="true" weight="1">\n')
    f.write('    <pl-answer correct=true>fission</pl-answer>\n')
    f.write('    <pl-answer correct=true>fusion</pl-answer>\n')
    f.write('    <pl-answer correct=true>inversion</pl-answer>\n')
    f.write('    <pl-answer correct=true>tiling</pl-answer>\n')
    if config['prefetch_supported']:
        f.write('    <pl-answer correct=true>prefetch</pl-answer>\n')
    f.write('  </pl-checkbox>\n')
    f.write("</pl-question-panel>\n")
    f.write('\n')
    f.write('<pl-hide-in-panel answer="true">\n')
    f.write('<br>\n')
    f.write("   <p>Explain your choice. This explanation will only be used for hand grading.</p>\n")
    f.write('   <pl-no-grading-text-area answers-name="comment"></pl-no-grading-text-area>\n')
    f.write('</pl-hide-in-panel>\n')
    f.write('<br>\n')
    f.write('<br>\n')
    f.write('\n')
    f.write("<pl-question-panel>\n")
    f.write('<p><b>PART(2)</b> Rewrite the given code snippet to optimize the cache performance of the code. <b>[80% points]</b></p>\n')
    f.write('<p>Scoring in this part depends on the performance improvement. The range of improvement that can be achieved vary for each question.</p>\n')
    f.write('<pl-file-editor file-name="submission.cpp" ace-mode="ace/mode/c_cpp" ace-theme="ace/theme/monokai">\n')
    f.write('{{params.code_sub}}\n')
    f.write('</pl-file-editor>\n')
    f.write('\n')
    f.write('</pl-question-panel>\n')
    f.write('\n')
    f.write('<pl-submission-panel>\n')
    f.write('  <pl-file-preview></pl-file-preview>\n')
    f.write('  <pl-external-grader-results></pl-external-grader-results>\n')
    f.write('</pl-submission-panel>\n')
    f.close();

def createGradingHooks(testFolder, regenerate):
    if regenerate == False:
        return

    gradingFile = testFolder + "/grading_hooks.py"
    if path.exists(gradingFile):
        copyfile(gradingFile, gradingFile + ".backup")

    f = open(testFolder + "/grading_hooks.py", "w")
    f.write("def gradeCheckbox(config, data, submitted, checkbox_grade):\n    #    Return a value between 0 and 1 to replace grade for checkbox.\n    #    Return None not to override anything\n    return None\n\n")
    f.write("def gradeCase(config, data, case):\n    #    Return a value between 0 and 1 to replace grade for a case.\n    #    Return None not to override anything\n    return None\n\n")
    f.write("def overrideGrading(config, data, results, currentGrading):\n    #    Return a value between 0 and 1 to replace final grade.\n    #    Return None not to override anything\n    return None\n\n")
    f.close();

if __name__ == '__main__':
    main()
