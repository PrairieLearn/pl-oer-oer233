import json
import os
import re
import subprocess


TESTS_DIR = "tests"
DETAILS_PATH = os.path.join(TESTS_DIR, "details.json")
INFO_PATH = os.getenv("INFO_PATH", "/grade/data/data.json")
QTSPIM_CMD = os.getenv("QTSPIM_CMD", "./QtSpimbot")

GENERIC_ERR_MSG = """An error occurred while running your submission...
Make sure your code runs **without exceptions.**
Contact course staff if error persists.
"""

STDOUT_EMPTY_ERR_MSG = """
Your submission does not output anything, please check if your bot finishes 
the provided amount of cycle. Instead of using jr $ra, you should enter an 
infinite loop (for example jump to the rest tag) so that your bot can be 
graded by QtSpimbot once 10,000,000 cycles have elapsed.
"""

STDERR_ERR_MSG = """
Your submission may be working but it outputted an non-empty stderr 
(for example, an exception was raisen), please double check your submission. 
"""

TIMEOUT_SECS = 25


def run_cmd(command):
    try:
        # These env vars are needed to ensure Qt5 runs fine without a display.
        qt_env = dict(
            os.environ,
            XDG_RUNTIME_DIR="./tmp",
            XDG_CACHE_HOME="./tmp",
            QT_QPA_PLATFORM="offscreen",
        )
        result = subprocess.run(
            command,
            env=qt_env,
            shell=True,
            timeout=TIMEOUT_SECS,
            capture_output=True,
            check=True,
            encoding="utf-8",
            errors="ignore",
        )
        stdout = result.stdout
        stderr = None
    except Exception as e:
        if isinstance(e, (subprocess.TimeoutExpired, subprocess.CalledProcessError)):
            stdout = e.stdout
            stderr = e.stderr
        else:
            stdout = None
            stderr = str(e)
    return (stdout, stderr)


def ungradable_json(output):
    return json.dumps({"gradable": False, "output": output})


def grade(student_s, part):
    command = QTSPIM_CMD + " -bot0 {} -{} {} -randompuzzle -grading".format(
        student_s, part, "-randommap" if part == "part2" else ""
    )
    stdout, stderr = run_cmd(command)
    if stderr:
        return ungradable_json(STDERR_ERR_MSG)
    elif stdout is None or not stdout:
        return ungradable_json(STDOUT_EMPTY_ERR_MSG)

    stdout = str(stdout)
    pattern = re.compile(r"PL AUTOGRADER JSON VERSION \d+\n")
    match = pattern.search(stdout)
    if match:
        return stdout[match.end() :]

    return ungradable_json(GENERIC_ERR_MSG)


def main():
    with open(INFO_PATH) as fp:
        info = json.load(fp)

    with open(DETAILS_PATH) as fp:
        details = json.load(fp)

    student_s = details["problem"] + ".s"
    part = details["part"]

    best_gradable_result = None
    first_error_result = None
    max_score = 0.0

    for _ in range(3):
        run_result_str = grade(student_s, part)

        try:
            run_result_data = json.loads(run_result_str)
            if run_result_data.get("gradable"):
                current_score = run_result_data.get("score", 0)
                if best_gradable_result is None or current_score > max_score:
                    max_score = current_score
                    best_gradable_result = run_result_str
            elif first_error_result is None:
                first_error_result = run_result_str
        except json.JSONDecodeError:
            if first_error_result is None:
                first_error_result = ungradable_json(run_result_str)

    if best_gradable_result is not None:
        print(best_gradable_result)
    elif first_error_result is not None:
        print(first_error_result)
    else:
        # This case should be unlikely
        print(ungradable_json(GENERIC_ERR_MSG))

    return


if __name__ == "__main__":
    main()
