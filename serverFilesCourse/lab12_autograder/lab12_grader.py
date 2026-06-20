from json import dumps, loads, load
from subprocess import Popen, PIPE, TimeoutExpired
from re import search

INFO_PATH = "./../data/data.json"
STUDENT_PATH = "./../student/"
TIMEOUT = 25

def check(submission):
    # very basic checks
    f = open(submission, 'r');
    lines = f.readlines()
    f.close()

    lines = map(lambda l: l.replace('__builtin_prefetch', 'builtin_prefetch'), lines)
    lines = ['void builtin_prefetch(const void *addr, ...);\n'] + list(lines)

    for l in lines:
        if search(r'# *include', l):
            if "filter.h" not in l:
                out = {
                    "gradable": False,
                    "message": l + '\nIncluding any additional files is not allowed.\n',
                    "score": 0
                }
                print(dumps(out))
                exit()
        elif "extern" in l:
            out = {
                "gradable": False,
                "message": l + '\nAccessing extern variables is not allowed.\n',
                "score": 0
            }
            print(dumps(out))
            exit()

        elif "__builtin_prefetch" in l:
            out = {
                "gradable": False,
                "message": '\nReplace __builtin_prefetch with PL specific function builtin_prefetch.\n',
                "score": 0
            }
            print(dumps(out))
            exit()

    # dumping file with changes
    f = open(submission, 'w')
    for l in lines:
        f.write(l)
    f.close()

    # compilation check
    p = Popen(["clang++", "--std=c++17", "-c", submission, "-o", "compilation_check.o"], stdout=PIPE, stderr=PIPE)
    retCode = p.wait()
    if retCode != 0:
        out = {
            "gradable": False,
            "message": str(p.communicate()[1])[2:-1].replace('\\n', '\n'),
            "score": 0
        }
        print(dumps(out))
        exit()

def compile_and_run(init, question, submission, cache):
    f = open(submission);
    lines = f.readlines()
    f.close()

    for i in range(len(lines)):
        if search(r'# *include', lines[i]):
            if "filter.h" in lines[i]:
                lines[i] = lines[i].replace("filter.h", 'filter_definitions.h')
                break

    submission = 'm_' + submission
    f = open(submission, 'w')
    for l in lines:
        f.write(l)
    f.close()

    files = [init, question, submission, 'main.cpp', 'cachesim.cpp', 'instrumented_filter.cpp', 'access.cpp']
    argsForPopen = ["clang++", "--std=c++17", "-o", "test"] + files
    p = Popen(argsForPopen, stdout=PIPE, stderr=PIPE)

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
            "message": "Compilation failed. Report error if error is not in submission.cpp:\n" + str(error)[2:-1].replace('\\n', '\n'),
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    p = Popen(["./test", str(cache['size']), str(cache['bsize']),
                         str(cache['asso']), str(cache['prefetch_delay'])], stdout=PIPE, stderr=PIPE)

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

def grade(data, result):
    tests = []
    score = 0

    out = {}
    out['name'] = 'Performance'
    out['max_points'] = 1
    if result['match'] == True:
        questionMisses = result['Question']['Accesses'] - result['Question']['Hits']
        submissionMisses = result['Submission']['Accesses'] - result['Submission']['Hits']

        scoring = [     { "threshold": 270000, "score" : 1},
                        { "threshold": 300000, "score" : 0.9},
                        { "threshold": 350000, "score" : 0.8},
                        { "threshold": 430000, "score" : 0.7},
                        { "threshold": 1300000, "score" : 0.6},
                        { "threshold": 1800000, "score" : 0.5},
                        { "threshold": 2400000, "score" : 0.4},
                        { "threshold": 2800000, "score" : 0.25} ]

        for threshold in scoring:
            limit = threshold['threshold']
            credit = threshold['score']

            if submissionMisses <= limit:
                score = credit
                break

        out['points'] = score
        out['message'] = ("Original Misses     : " + str(questionMisses) + '\n'
                        + "Submission Misses   : " + str(submissionMisses) + '\n'
                        + "\nNote: The miss count does not include prefetch accesses.\n"
              )
    else:
        out['message'] = "Results of submission code do not match the result of question code."
        out['points'] = 0

    tests.append(out)

    output = {}
    output["tests"] = tests
    output["succeeded"] = True
    output["score"] = score
    return output

def main():
    with open(INFO_PATH, encoding="utf-8") as fp:
        data = load(fp)

    submission = 'filter_submission.cpp'
    check(submission)
    question = "filter.cpp"
    init = 'init_filter.cpp'
    result = compile_and_run(init, question, submission, data['params']['cache'])
    out = grade(data, result)

    print(dumps(out))
    return

if __name__ == "__main__":
    main()
