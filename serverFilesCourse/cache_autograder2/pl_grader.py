from json import dumps, loads, load
from subprocess import Popen, PIPE, TimeoutExpired
from instrumentation import Instrumentor
from clang.cindex import Config
from grading_hooks import gradeCase, overrideGrading, gradeCheckbox

INFO_PATH = "./../data/data.json"
STUDENT_PATH = "./../student/"
TIMEOUT = 25
PERCENTAGE_CHECKBOX = 0.0   # Changed to remove grading for checkboxes
PERCENTAGE_CACHE = 1.0      # Changed to remove grading for checkboxes

def check_and_instrument(config):
    submissionFile = 'submission.cpp'
    suffix = 'Submission'
    if "definitionFile" in config.keys():
        definitionFile = config["definitionFile"]
    else:
        definitionFile = 'definitions.h'

    try:
        f = open(definitionFile)
        f.close()
    except IOError:
        definitionFile = None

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

    # instrument code
    Config.set_library_file("/usr/lib/x86_64-linux-gnu/libclang-6.0.so.1")
    instrumentor = Instrumentor("submission_cache_access", config);
    content = instrumentor.instrument_function(submissionFile, definitionFile, suffix)
    warnings = ''
    for w in instrumentor.getWarnings() :
        warnings = warnings + w

    if warnings != '':
        out = {
            "gradable": False,
            "message": warnings,
            "score": 0
        }
        print(dumps(out))
        exit()


    # Generating instrumented_submission.cpp
    f = open("instrumented_submission.cpp", 'w')
    for l in content:
        f.write(l + '\n')
    f.close()

    # Generating accessFunctions2.cpp
    f = open('accessFunctions2.cpp', 'w')
    if definitionFile != None:
        f.write('#include "definitionsWithoutGlobals.h"\n')
    f.write('#include "cachesim.h"\n')
    f.write('\n')
    f.write('extern CacheSimulator simulator;\n')

    if "variables" in config.keys():
        for name in config["variables"].keys():
            f.write('extern unsigned long ' + name + 'SubmissionAddressOffset;\n')

    f.write('\n')
    # adding access functions
    for fun in instrumentor.getFunctions():
        f.write(fun + '\n')
    f.close()

def compile_and_run(config, data):
    # compilation
    p = Popen(["clang++", "--std=c++17", "-o", "test",
               "main.cpp",
               "initialization.cpp",
               "instrumented_answer.cpp",
               "instrumented_question.cpp",
               "instrumented_submission.cpp",
               "accessFunctions1.cpp",
               "accessFunctions2.cpp",
               "cachesim.cpp"], stdout=PIPE, stderr=PIPE)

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

    p = Popen(["./test", str(data['params']['size']), str(data['params']['bsize']),
                         str(data['params']['asso']), str(data['params']['prefetch_delay'])], stdout=PIPE, stderr=PIPE)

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

def grade(data, config, results):
    tests = []
    final_score = 0
    currentGrading = {}

#    Commented out to remove grading for checkboxes
    if "checkbox" in data["submitted_answers"].keys():
        out, checkbox_grade = grade_checkbox(data, config)
        tests.append(out)


    currentGrading['cases'] = {}
    numCases = results['cases']
    score = 0
    for i in range(numCases):
        out = {}
        out['name'] = 'Performance Case ' + str(i)
        out['max_points'] = 1
        case = results['case' + str(i)]
        if case['match'] == True:
            newscore, scoringData = scoreTestCase(config, data, case)
            currentGrading['cases'][str(i)] = newscore
            score = score + newscore
            out['points'] = newscore
            out['message'] = ("Original Misses     : " + str(scoringData['questionMisses']) + '\n'
                            + "Solution Misses     : " + str(scoringData['answerMisses']) + '\n'
                            + "Submission Misses   : " + str(scoringData['submissionMisses']) + '\n'
                            + "\nNote: The miss count does not include prefetch accesses.\n"
                  )
        else:
            out = {
                "gradable": False,
                "message": "Actual output of submitted code does not match the expected output of original code in the problem.\n",
                "succeeded": False,
                "score": 0
            }
            print(dumps(out))
            exit()

        tests.append(out)

    final_score = final_score + (score / numCases) * PERCENTAGE_CACHE

    gradeOverride = overrideGrading(config, data, results, currentGrading)
    if gradeOverride != None:
        final_score = gradeOverride['final_score']
        tests = gradeOverride['tests']

    output = {}
    output["tests"] = tests
    output["succeeded"] = True
    output["score"] = final_score
    return output

def grade_checkbox(data, config):
    checkbox_grade = 0
    submitted = set(list(data["submitted_answers"]["checkbox"]))
    submitted_tech = []
    for s in submitted:
        for p in data['params']['checkbox']:
            if p['key'] == s:
                submitted_tech.append(p['html'])
                break

    # for checkbox_answer in config['scoring']['checkbox']:
    #     correct_tech = []
    #     for tech_improves_performance in checkbox_answer.keys():
    #         if checkbox_answer[tech_improves_performance]:
    #             correct_tech.append(tech_improves_performance)
    #
    #     correct = set()
    #     for c in correct_tech:
    #         for k in data['params']['checkbox']:
    #             if k['html'] == c:
    #                 correct.add(k['key'])
    #                 break
    #
    #     if submitted == correct:
    #         checkbox_grade = 1
    #         break

    message = 'Checkbox Submission:\n\n'
    for s in submitted_tech:
        message = message + s + ', '
    message = message[:-2] + '\n'

    out = {}
    out['name'] = 'Optimization Selection'
    out['max_points'] = 0
    out['message'] = message

    gradeOverride = gradeCheckbox(config, data, submitted, checkbox_grade)
    if gradeOverride != None:
        checkbox_grade = gradeOverride

    out['points'] = checkbox_grade

    return out, checkbox_grade

def scoreTestCase(config, data, case):
    if case['Submission']['Accesses'] == 0:
        out = {
            "gradable": False,
            "message": "Number of memory accesses in submitted code is 0. Not gradable.\n\n",
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    questionHitRate = case['Question']['Hits'] / case['Question']['Accesses']
    answerHitRate = case['Answer']['Hits'] / case['Answer']['Accesses']
    submissionHitRate = case['Submission']['Hits'] / case['Submission']['Accesses']

    if (answerHitRate <= questionHitRate):
        improvement = 1 # should never happen in a proper question
    else:
        improvement = (submissionHitRate - questionHitRate) / (answerHitRate - questionHitRate)

    if improvement > 1:
        improvement = 1
    elif improvement < 0:
        improvement = 0

    newscore = 0
    if 'scoring' in config.keys():
        for threshold in config['scoring']["limits"]:
            limit = threshold['threshold']
            credit = threshold['score']

            if config['scoring']['basis'] == "misses":
                misses = case['Submission']['Accesses'] - case['Submission']['Hits']
                if misses <= limit:
                    newscore = credit
                    break

            elif config['scoring']['basis'] == "hits":
                hits = case['Submission']['Hits']
                if misses >= limit:
                    newscore = credit
                    break

            elif config['scoring']['basis'] == "hit rate":
                if submissionHitRate >= limit:
                    newscore = credit
                    break

            elif config['scoring']['basis'] == "miss rate":
                missRate = 1 - submissionHitRate
                if missRate <= limit:
                    newscore = credit
                    break

            elif config['scoring']['basis'] == "hit rate relative to answer":
                hitRateOverAns = submissionHitRate / answerHitRate
                if hitRateOverAns >= limit:
                    newscore = credit
                    break

            elif config['scoring']['basis'] == "hit rate relative to question":
                hitRateOverQues = submissionHitRate / questionHitRate
                if hitRateOverQues >= limit:
                    newscore = credit
                    break

            elif config['scoring']['basis'] == "submission improvement over answer improvement":
                hitRateOverQues = submissionHitRate / questionHitRate
                if hitRateOverQues >= limit:
                    newscore = credit
                    break

    else:
        newscore = improvement

    gradeOverride = gradeCase(config, data, case)
    if gradeOverride != None:
        newscore = gradeOverride

    scoringData = {}
    scoringData['questionHitRate'] = questionHitRate
    scoringData['answerHitRate'] = answerHitRate
    scoringData['submissionHitRate'] = submissionHitRate
    scoringData['questionMisses'] = case['Question']['Accesses'] - case['Question']['Hits']
    scoringData['answerMisses'] = case['Answer']['Accesses'] - case['Answer']['Hits']
    scoringData['submissionMisses'] = case['Submission']['Accesses'] - case['Submission']['Hits']
    scoringData['improvement'] = improvement

    return newscore, scoringData

def main():
    with open(INFO_PATH, encoding="utf-8") as fp:
        data = load(fp)

    # read config file
    f = open('config.json')
    config = load(f)
    f.close()

    check_and_instrument(config)
    results = compile_and_run(config, data)
    out = grade(data, config, results)

    print(dumps(out))
    return

if __name__ == "__main__":
    main()
