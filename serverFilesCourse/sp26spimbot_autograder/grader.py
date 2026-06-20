import json
import os
import random
import re
import subprocess

TESTS_DIR = "tests"
DETAILS_PATH = os.path.join(TESTS_DIR, "details.json")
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

HANG_ERR_MSG = """
Your submission appears to have hung (the grader detected that the Qt window froze).
Make sure your program does not get stuck before the required number of cycles have elapsed.
"""

HANG_STDERR_PATTERN = re.compile(
    r"this plugin does not support propagatesizehints\(\)", re.IGNORECASE
)


def filter_stderr(stderr):
    # This is a known issue on macOS, but should not occur on the linux based docker grader
    # keeping this here for testing and debugging purposes.
    IGNORED_STDERR_PATTERNS = re.compile(
        r"qt\.qpa\.fonts",
        re.IGNORECASE,
    )

    if not stderr:
        return stderr
    lines = [
        line for line in stderr.splitlines() if not IGNORED_STDERR_PATTERNS.search(line)
    ]
    return "\n".join(lines) if lines else None


def run_cmd(command, timeout=TIMEOUT_SECS):
    try:
        # These env vars are needed to ensure Qt runs fine without a display.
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
            timeout=timeout,
            capture_output=True,
            check=True,
            encoding="utf-8",
            errors="ignore",
        )
        stdout = result.stdout
        stderr = None
    except Exception as e:
        if isinstance(e, (subprocess.TimeoutExpired, subprocess.CalledProcessError)):
            stdout = (
                e.stdout.decode("utf-8", errors="ignore")
                if isinstance(e.stdout, bytes)
                else e.stdout
            )
            stderr = (
                e.stderr.decode("utf-8", errors="ignore")
                if isinstance(e.stderr, bytes)
                else e.stderr
            )
        else:
            stdout = None
            stderr = str(e)
    return (stdout, stderr)


def ungradable_json(output):
    return json.dumps({"gradable": False, "output": output})


def parse_result(stdout, stderr):
    if stderr and HANG_STDERR_PATTERN.search(stderr):
        return ungradable_json(HANG_ERR_MSG)
    stderr = filter_stderr(stderr)
    if stderr:
        return ungradable_json(f"{STDERR_ERR_MSG} with stderr: {stderr}")
    elif stdout is None or not stdout:
        return ungradable_json(STDOUT_EMPTY_ERR_MSG)

    stdout = str(stdout)
    pattern = re.compile(r"PL AUTOGRADER JSON VERSION \d+\n")
    match = pattern.search(stdout)
    if match:
        return stdout[match.end() :]

    return ungradable_json(GENERIC_ERR_MSG)


def best_of_three(run_fn):
    best_gradable_result = None
    first_error_result = None
    max_score = 0.0

    for _ in range(3):
        run_result_str = run_fn()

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
        return best_gradable_result
    elif first_error_result is not None:
        return first_error_result
    else:
        # This case should be unlikely
        return ungradable_json(GENERIC_ERR_MSG)


def grade_part1(student_s):
    def run():
        puzzleseed = random.randint(1, 314159265358)
        command = QTSPIM_CMD + " -bot0 {} -part1 -puzzleseed {} -grading".format(
            student_s, puzzleseed
        )
        stdout, stderr = run_cmd(command)
        return parse_result(stdout, stderr)

    return best_of_three(run)


def grade_part2(student_s):
    def run():
        mapseed = random.randint(1, 314159265358)
        puzzleseed = random.randint(1, 314159265358)
        command = (
            QTSPIM_CMD
            + " -bot0 {} -part2 -mapseed {} -puzzleseed {} -grading".format(
                student_s, mapseed, puzzleseed
            )
        )
        stdout, stderr = run_cmd(command)
        return parse_result(stdout, stderr)

    return best_of_three(run)


def grade_onboarding(student_s):
    command = QTSPIM_CMD + f" -bot0 {student_s} -onboarding -grading"
    stdout, stderr = run_cmd(command)
    return parse_result(stdout, stderr)

def grade_ga13(student_s):
    # lowering timeout threshold for this assignment, in seconds
    timeout = 10
    
    # joining the user segment file with the student's submission for grading here
    USER_SEGMENT_PATH = "interrupt_handler_user_segment.s"


    combined_s = student_s + ".combined.s"
    with open(USER_SEGMENT_PATH, encoding="utf-8") as user_seg, open(student_s, encoding="utf-8") as student:
        combined = user_seg.read() + "\n" + student.read()
    with open(combined_s, "w", encoding="utf-8") as f:
        f.write(combined)
    try:
        command = QTSPIM_CMD + f" -bot0 {combined_s} -ga -grading"
        stdout, stderr = run_cmd(command, timeout)
        return parse_result(stdout, stderr)
    finally:
        os.remove(combined_s)

def main():
    with open(DETAILS_PATH) as fp:
        details = json.load(fp)

    student_s = details["problem"] + ".s"
    part = details["part"]

    if part == "part1":
        result = grade_part1(student_s)
    elif part == "part2":
        result = grade_part2(student_s)
    elif part == "onboarding":
        result = grade_onboarding(student_s)
    elif part == "interrupt_handler":
        result = grade_ga13(student_s)
    else:
        result = ungradable_json(GENERIC_ERR_MSG)

    print(result)


if __name__ == "__main__":
    main()
