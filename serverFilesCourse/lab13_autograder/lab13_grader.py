from json import dumps, loads, load
from subprocess import Popen, PIPE, TimeoutExpired
from re import search
import grade_mv_mult
import grade_mandelbrot
import grade_compiler_vec

INFO_PATH = "./../data/data.json"
STUDENT_PATH = "./../student/"
TIMEOUT = 25

def check(target):
    # very basic checks
    if target in ['mandelbrot', 'mv-mult']:
        submission = target + '.cpp'
        decFiles = [target + '.h', 'xmmintrin.h']
        compiler = ['g++']
        options = ["-Wall",  "-msse", "-mfpmath=sse"]
    else:
        submission = target + '.c'
        decFiles = ["declarations.h"]
        compiler = ['clang']
        options = ["-Wall -g -O2 -std=c99"]

    f = open(submission);
    lines = f.readlines()
    f.close()

    for l in lines:
        if search(r'# *include', l):
            invalid = True
            for decFile in decFiles:
                if decFile in l:
                    invalid = False
            if invalid:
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

    # compilation check


    p = Popen(compiler + options + ["-c", submission, "-o", "compilation_check.o"], stdout=PIPE, stderr=PIPE)
    retCode = p.wait()
    if retCode != 0:
        out = {
            "gradable": False,
            "message": str(p.communicate()[1])[2:-1].replace('\\n', '\n'),
            "score": 0
        }
        print(dumps(out))
        exit()

def main():
    with open(INFO_PATH, encoding="utf-8") as fp:
        data = load(fp)

    config = {}
    grader_messages = {}
    grader_messages['compilation_fail'] = "Compilation Failed: {test_name} "
    grader_messages['execution_fail'] = "Execution Failed: {test_name}"
    grader_messages['failed_test'] = "Failed Test: {test_name}"
    grader_messages['passed_test'] = "Passed Test: {test_name}"
    config["grader_messages"] = grader_messages
    config['config_directory'] = './'

    target = data['params']['target']
    check(target)

    if target == 'mv-mult':
        score, message = grade_mv_mult.grade(config, 'dummy', './')
    elif target == 'mandelbrot':
        score, message = grade_mandelbrot.grade(config, 'dummy', './')
    else:
        score, message = grade_compiler_vec.grade(config, 'dummy', './', target)

    out = {
        "gradable": True,
        "message": message,
        "score": score
    }
    print(dumps(out))

    return

if __name__ == "__main__":
    main()
