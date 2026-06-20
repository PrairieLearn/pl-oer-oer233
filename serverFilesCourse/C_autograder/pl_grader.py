from json import dumps, loads, load
from multiprocessing import Pool
from subprocess import Popen, PIPE, TimeoutExpired
from codeProcessing import securityCheck
from generator import generateMain
from clang.cindex import Config
import grade

INFO_PATH = "./../data/data.json"
STUDENT_PATH = "./../student/"
TIMEOUT = 25

def write_results(result):
    f = open("results.json", "w")
    f.write(dumps(result))
    f.close()
    return

def get_tests(data):
    tests_param = data['params']['tests']

    test_objs = []
    if type(tests_param) == list:
        for e in tests_param:
            if isinstance(e, str):
                with open(e, encoding="utf-8") as fp:
                    test_objs.append(load(fp))
            else:
                test_objs.append(load(fp))
    else:
        test_objs.append(data['params']['tests'])

    return test_objs

def check_files(tc):
    student_files = tc['student files']
    for sf in student_files:
        # Security check
        isSecure, warnings = securityCheck(sf)
        if not isSecure:
            out = {
                "gradable": False,
                "message": warnings,
                "score": 0
            }
            write_results(out)
            exit()

        # Compilation Check
        compilation_check(sf, tc)

def compilation_check(sf, tc):
    # compilation check
    compiler = ['clang++']
    if 'compilation flags' in tc:
        cmd = compiler + tc['compilation flags'] + ["-c"] + [sf] + ['-o', 'sf.o']
    else:
        cmd = compiler + ["--std=c++17", "-c", sf, "-o", "sf.o"]
    p = Popen(cmd, stdout=PIPE, stderr=PIPE)
    retCode = p.wait()
    if retCode != 0:
        out = {
            "gradable": False,
            "message": str(p.communicate()[1])[2:-1].replace('\\n', '\n'),
            "score": 0
        }
        write_results(out)
        exit()

def compile_test_files(tc):
    exe_name = 'test'
    if "executable name" in tc:
        exe_name = tc['executable name']
    elif 'make target' in tc:
        exe_name = tc["make target"]

    compiler = ['clang++']
    if 'make target' in tc:
        cmd = ["make", tc["make target"]]
    else:
        if 'compilation flags' in tc:
            cmd = compiler + tc['compilation flags'] + ["-o", exe_name] + tc['student files']
        else:
            cmd = compiler + ["--std=c++17", "-o", exe_name] + tc['student files']

        if "other files" in tc:
            cmd = cmd + tc["other files"]

    p = Popen(cmd, stdout=PIPE, stderr=PIPE)

    try:
        out, error = p.communicate(timeout = TIMEOUT)
    except TimeoutExpired:
        out = {
            "gradable": False,
            "message": "Compilation failed with 25s timeout. Report error if you see this.",
            "succeeded": False,
            "score": 0
        }
        write_results(out)
        exit()

    retCode = p.returncode
    if retCode != 0:
        out = {
            "gradable": False,
            "message": "Compilation failed. Report error if error is not in submission.cpp:\n" + str(error)[2:-1].replace('\\n', '\n'),
            "succeeded": False,
            "score": 0
        }
        write_results(out)
        exit()

    return exe_name

def run_test(test_args):
    # checks done. Compilation done, run now
    tc, t, exe_name = test_args[0], test_args[1], test_args[2]
    cmd = ['./' + exe_name]
    if 'test args' in t:
        cmd = cmd + t['test args']

    p = Popen(cmd, stdout=PIPE, stderr=PIPE)

    try:
        out, error = p.communicate(timeout = TIMEOUT)
    except TimeoutExpired:
        out = {
            "gradable": False,
            "message": "Submission timed out: Check for long running / infinite loops.",
            "succeeded": False,
            "score": 0
        }
        return ""

    retCode = p.returncode
    runtimeErr = False
    if 'normal exit codes' in tc:
        if retCode not in tc['normal exit codes']:
            runtimeErr = True
    elif retCode != 0:
        runtimeErr = True

    if runtimeErr:
        error = ''
        if retCode == -11:
            error = "Probably Segmentation Fault"

        out = {
            "gradable": False,
            "message": "Runtime Error. Error code is: " + str(retCode) + ". Error is: \n\n" + error,
            "succeeded": False,
            "score": 0
        }
        return str(out)[2:-1].replace('\\n', '\n')

    result = str(out)[2:-1].replace('\\n', '\n')
    return result

def run_grading(grading_args):
    tc, t, recorded_stdout = grading_args[0], grading_args[1], grading_args[2]
    cmd = 'grade.' + tc['grading function'] + "(recorded_stdout"
    if 'grading args' in t:
         for arg in t['grading args']:
             cmd += ', ' + str(arg)
    cmd += ')'
    score = eval(cmd)

    if type(score) == float or type(score) == int:
        result = {}
        if 'test name' in tc:
            result['name'] = tc['test name'] + str(tc['tests'].index(t) + 1)
        else:
            result['name'] = 'Test ' + str(tc['tests'].index(t) + 1)

        if 'points' in t:
            points = t['points']
        else:
            points = tc['points']
        result['max_points'] = points

        result['points'] = score * points
        return [result]

    elif type(score) == list:
        return score

def main():
    with open(INFO_PATH, encoding="utf-8") as fp:
        data = load(fp)

    Config.set_library_file("/usr/lib/x86_64-linux-gnu/libclang-10.so.1")
    test_configs = get_tests(data)
    test_results = []
    for tc in test_configs:
        check_files(tc)
        exe_name = compile_test_files(tc)

        test_args = []
        for t in tc['tests']:
            test_args.append([tc, t, exe_name])

        with Pool(1) as p:       # Default pool size = cpu count
            stdouts = p.map(run_test, test_args)

        grading_args = []
        for t in tc['tests']:
            index_of_t = tc['tests'].index(t)
            grading_args.append([tc, t, stdouts[index_of_t]])

        with Pool(1) as p:       # Default pool size = cpu count
            test_grades = p.map(run_grading, grading_args)

        for tg in test_grades:
            test_results += tg

    total_points = 0
    total_max_points = 0

    for tr in test_results:
        total_points += tr['points']
        total_max_points += tr['max_points']

    output = {}
    output["tests"] = test_results
    output["succeeded"] = True
    output["score"] = total_points / total_max_points

    write_results(output)
    return

if __name__ == "__main__":
    main()
