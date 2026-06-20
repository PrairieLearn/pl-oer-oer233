import json
import os
import re
import subprocess
import sys


TESTS_DIR = "tests"
DETAILS_PATH = os.path.join(TESTS_DIR, "details.json")
INFO_PATH = os.getenv("INFO_PATH", "/grade/data/data.json")
QTSPIM_CMD = os.getenv("QTSPIM_CMD", "./QtSpimbot")

GENERIC_ERR_MSG = """An error occurred while running your submission...
Make sure your code runs without exceptions.
Contact course staff if error persists.
"""

def run_cmd(command):
    try:
        # These env vars are needed to ensure Qt5 runs fine without a display.
        qt_env = dict(os.environ, XDG_RUNTIME_DIR='.', QT_QPA_PLATFORM='offscreen')
        result = subprocess.run(command, env=qt_env,
                shell=True, timeout=None,
                capture_output=True, check=True,
                encoding="utf-8", errors="ignore")
        stdout = result.stdout
        stderr = None
    except subprocess.CalledProcessError as e:
        stdout = e.stdout
        stderr = e.stderr
    except Exception as e:
        stdout = None
        stderr = str(e)

    return (stdout, stderr)


def ungradable_json(output):
    return json.dumps({
        "gradable": False,
        "output": output
    })


def grade(student_s, part):
    command = QTSPIM_CMD + " -bot0 {} -{} -grading".format(student_s, part)
    stdout, stderr = run_cmd(command)
    if stderr:
        return ungradable_json(stderr)
    elif stdout is None or not stdout:
        return ungradable_json(GENERIC_ERR_MSG)

    stdout = str(stdout)
    pattern = re.compile(r"PL AUTOGRADER JSON VERSION \d+\n")
    match = pattern.search(stdout)
    if match:
        return stdout[match.end():]

    # No match
    print(f"Could not parse results from QtSpimbot binary. Raw output:\n{stdout}", file=sys.stderr)
    return ungradable_json(GENERIC_ERR_MSG)


def main():
    with open(INFO_PATH) as fp:
        info = json.load(fp)

    with open(DETAILS_PATH) as fp:
        details = json.load(fp)

    student_s = details['problem'] + ".s"
    part = details['part']
    out_json = grade(student_s, part)

    print(out_json)
    return


if __name__ == "__main__":
    main()
