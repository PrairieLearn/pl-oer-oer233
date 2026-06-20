from json import dumps, loads, load
from subprocess import Popen, PIPE, TimeoutExpired
from codeProcessing import securityCheck
from codeProcessing import has_loops_or_conditionals
from generator import generateMain
from clang.cindex import Config
try:
    from grading_hooks import grade
    grading_hooks_available = True
except:
    grading_hooks_available = False;

INFO_PATH = "./../data/data.json"
STUDENT_PATH = "./../student/"
TIMEOUT = 25

def check(questionFile, submissionFile):
    # compilation check
    p = Popen(["clang++", "--std=c++17", "-c", submissionFile, "-o", "submission.o"], stdout=PIPE, stderr=PIPE)
    retCode = p.wait()
    if retCode != 0:
        out = {
            "gradable": False,
            "message": str(p.communicate()[1])[2:-1].replace('\\n', '\n'),
            "score": 0
        }
        print(dumps(out))
        exit()

    # Security check
    isSecure, warnings = securityCheck(submissionFile, questionFile)
    if not isSecure:
        out = {
            "gradable": False,
            "message": warnings,
            "score": 0
        }
        print(dumps(out))
        exit()

    # Check for loops and other illegal constructs
    submissionFile = open(submissionFile).read()

    isValid, warnings = has_loops_or_conditionals(submissionFile)
    
    if not isValid:
        out = {
            "gradable": False,
            "message": warnings,
            "score": 0
        }
        print(dumps(out))
        exit()
    

def compile_and_run(submissionFile):
    # compilation
    p = Popen(["clang++", "--std=c++17", "-o", "test",
               "main.cpp",
               submissionFile],
                stdout=PIPE, stderr=PIPE)

    try:
        out, error = p.communicate(timeout = TIMEOUT)
    except TimeoutExpired:
        out = {
            "gradable": False,
            "message": "Compilation failed with 25s timeout. Report error if you see this.",
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    retCode = p.returncode
    if retCode != 0:
        out = {
            "gradable": False,
            "message": "Compilation failed. Report error if error is not in countOnes.cpp:\n" + str(error)[2:-1].replace('\\n', '\n'),
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    p = Popen(["./test"], stdout=PIPE, stderr=PIPE)

    try:
        out, error = p.communicate(timeout = TIMEOUT)
    except TimeoutExpired:
        out = {
            "gradable": False,
            "message": "Submission timed out: Check for long running / infinite loops.",
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    retCode = p.returncode
    if retCode != 0:
        error = ''
        if retCode == -11:
            error = "Segmentation Fault"

        out = {
            "gradable": False,
            "message": "Runtime Error. Error code is: " + str(retCode) + ". Error message is: \n\n" + error,
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    result = str(out)[2:-1].replace('\\n', '\n')
    f = open("rawTestResults.json", 'w')
    f.write(result)
    f.close()
    return loads(result)

def grade_default(results):
    numCases = results['cases']
    score = 0
    tests = []

    for i in range(numCases):
        out = {}
        out['name'] = 'Case ' + str(i)
        out['max_points'] = 1
        case = results['case' + str(i)]
        if case['match'] == True:
            points = 1
            score = score + points
            out['points'] = points
        else:
            out['points'] = 0

        tests.append(out)

    final_score = score / numCases

    if grading_hooks_available:
        final_score, tests = grade(results)

    output = {}
    output["tests"] = tests
    output["succeeded"] = True
    output["score"] = final_score
    return output

def main():
    with open(INFO_PATH, encoding="utf-8") as fp:
        data = load(fp)

    Config.set_library_file("/usr/lib/x86_64-linux-gnu/libclang-6.0.so.1")

    questionFile = 'question.cpp'
    submissionFile = 'countOnes.cpp'

    check(questionFile, submissionFile)
    generateMain(questionFile, submissionFile, data)
    results = compile_and_run(submissionFile)
    out = grade_default(results)

    print(dumps(out))
    return

if __name__ == "__main__":
    main()
