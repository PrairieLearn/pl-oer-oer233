import json
import os
import re
import subprocess
import tempfile

TOTAL_POINTS = 70


def parse_value(value):
    value = value.lower()
    if "x" in value or "z" in value:
        return None

    try:
        return int(value, 16)
    except ValueError:
        return None


def parse_trace(output):
    trace = []

    pattern = re.compile(
        r"PLTRACE\s+"
        r"time=(\d+)\s+"
        r"rs=(\d+)\s+"
        r"rt=(\d+)\s+"
        r"rd=(\d+)\s+"
        r"wr_enable=([01])\s+"
        r"alu_op=(\d+)\s+"
        r"Rrs=([0-9a-fA-FxXzZ]+)\s+"
        r"Rrt=([0-9a-fA-FxXzZ]+)\s+"
        r"alu_out=([0-9a-fA-FxXzZ]+)\s+"
        r"reset=([01])"
    )

    for line in output.splitlines():
        match = pattern.search(line)

        if not match:
            continue

        trace.append({
            "time": int(match.group(1)),
            "rs": int(match.group(2)),
            "rt": int(match.group(3)),
            "rd": int(match.group(4)),
            "wr_enable": int(match.group(5)),
            "alu_op": int(match.group(6)),
            "Rrs": parse_value(match.group(7)),
            "Rrt": parse_value(match.group(8)),
            "alu_out": parse_value(match.group(9)),
            "reset": int(match.group(10)),
        })

    return trace


def check_add(trace):
    for row in trace:
        if row["reset"]:
            continue

        correct_sources = (
            (row["rs"] == 9 and row["rt"] == 2)
            or
            (row["rs"] == 2 and row["rt"] == 9)
        )

        if (
            correct_sources
            and row["rd"] == 3
            and row["alu_op"] == 0x2
            and row["wr_enable"] == 1
        ):
            return True

    return False


def check_or(trace):
    for row in trace:
        if row["reset"]:
            continue
        if (
            row["rs"] == 2
            and row["rt"] == 2
            and row["rd"] == 8
            and row["alu_op"] == 0x5
            and row["wr_enable"] == 1
        ):
            return True

    return False


def check_sub(trace):
    for row in trace:
        if row["reset"]:
            continue

        if (
            row["rs"] == 5
            and row["rt"] == 6
            and row["rd"] == 7
            and row["alu_op"] == 0x3
            and row["wr_enable"] == 1
        ):
            return True

    return False


def check_xor(trace):
    for row in trace:
        if row["reset"]:
            continue

        correct_sources = (
            (row["rs"] == 10 and row["rt"] == 11)
            or
            (row["rs"] == 11 and row["rt"] == 10)
        )

        if (
            correct_sources
            and row["rd"] == 12
            and row["alu_op"] == 0x7
            and row["wr_enable"] == 1
        ):
            return True

    return False

def check_and(trace):
    for row in trace:
        if row["reset"]:
            continue

        correct_sources = (
            (row["rs"] == 10 and row["rt"] == 4)
            or
            (row["rs"] == 4 and row["rt"] == 10)
        )

        if (
            correct_sources
            and row["rd"] == 13
            and row["alu_op"] == 0x4
            and row["wr_enable"] == 1
        ):
            return True

    return False


def check_nor(trace):
    for row in trace:
        if row["reset"]:
            continue

        correct_sources = (
            (row["rs"] == 7 and row["rt"] == 5)
            or
            (row["rs"] == 5 and row["rt"] == 7)
        )

        if (
            correct_sources
            and row["rd"] == 6
            and row["alu_op"] == 0x6
            and row["wr_enable"] == 1
        ):
            return True
    return False

def check_no_write(trace):
    consecutive = 0

    for row in trace:
        if row["reset"]:
            consecutive = 0
            continue

        if (
            row["alu_op"] == 0
            and row["wr_enable"] == 0
            and row["rs"] != 0
            and row["rt"] != 0
            and row["rd"] != 0
        ):
            consecutive += 1

            if consecutive >= 1:
                return True
        else:
            consecutive = 0

    return False

def make_monitor():
    return r"""
module grader_monitor;
    always @(posedge simple_machine_test.clock) begin
        #1;
        $display(
            "PLTRACE time=%0t rs=%0d rt=%0d rd=%0d wr_enable=%0d alu_op=%0d Rrs=%h Rrt=%h alu_out=%h reset=%0d",
            $time,
            simple_machine_test.rs,
            simple_machine_test.rt,
            simple_machine_test.rd,
            simple_machine_test.wr_enable,
            simple_machine_test.alu_op,
            simple_machine_test.machine.Rrs,
            simple_machine_test.machine.Rrt,
            simple_machine_test.machine.alu_out,
            simple_machine_test.reset
        );
    end
endmodule
"""


def main():
    student_tb = "/grade/student/simple_machine_tb.v"

    grader_dir = os.path.dirname(os.path.abspath(__file__))
    component_lib = os.path.join(grader_dir, "component_lib.v")
    simple_machine = os.path.join(grader_dir, "simple_machine.v")

    if not os.path.exists(student_tb):
        result = {
            "score": 0,
            "tests": [{
                "name": "Submission",
                "max_points": TOTAL_POINTS,
                "points": 0,
                "output": "simple_machine_tb.v was not found."
            }]
        }

        print(json.dumps(result))
        return

    with tempfile.TemporaryDirectory() as temp_dir:
        monitor_file = os.path.join(temp_dir, "grader_monitor.v")
        executable = os.path.join(temp_dir, "simple_machine_grader")

        with open(monitor_file, "w") as f:
            f.write(make_monitor())

        compile_command = [
            "iverilog",
            "-Wall",
            "-s", "simple_machine_test",
            "-s", "grader_monitor",
            "-o", executable,
            component_lib,
            simple_machine,
            student_tb,
            monitor_file,
        ]

        compile_result = subprocess.run(
            compile_command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if compile_result.returncode != 0:
            result = {
                "score": 0,
                "tests": [{
                    "name": "Compilation",
                    "max_points": TOTAL_POINTS,
                    "points": 0,
                    "output": (
                        "Your test bench did not compile.\n\n"
                        + compile_result.stderr
                    )
                }]
            }

            print(json.dumps(result))
            return

        try:
            simulation = subprocess.run(
                ["vvp", executable],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=8
            )
        except subprocess.TimeoutExpired:
            result = {
                "score": 0,
                "tests": [{
                    "name": "Simulation",
                    "max_points": TOTAL_POINTS,
                    "points": 0,
                    "output": (
                        "Your test bench timed out. "
                        "Make sure it eventually reaches $finish."
                    )
                }]
            }

            print(json.dumps(result))
            return

        trace = parse_trace(simulation.stdout)
        # import sys
        # print("SIM OUTPUT:", file=sys.stderr)
        # print(simulation.stdout, file=sys.stderr)

        # print("PARSED TRACE:", file=sys.stderr)
        # for row in trace:
        #     print(row, file=sys.stderr)

        if not trace:
            result = {
                "score": 0,
                "tests": [{
                    "name": "Simulation",
                    "max_points": TOTAL_POINTS,
                    "points": 0,
                    "output": (
                        "The grader could not observe the required "
                        "test bench signals."
                    )
                }]
            }

            print(json.dumps(result))
            return

        add_pass = check_add(trace)
        or_pass = check_or(trace)
        sub_pass = check_sub(trace)
        xor_pass = check_xor(trace)
        and_pass = check_and(trace)
        nor_pass = check_nor(trace)
        no_write_pass = check_no_write(trace)

        tests = [
            {
                "name": "Addition: R[3] = R[9] + R[2]",
                "max_points": 10,
                "points": 10 if add_pass else 0,
                "output": (
                    "Passed."
                    if add_pass
                    else "Missing the required addition test."
                )
            },
            {
                "name": "OR: R[8] = R[2] | R[2]",
                "max_points": 10,
                "points": 10 if or_pass else 0,
                "output": (
                    "Passed."
                    if or_pass
                    else "Missing the required OR test."
                )
            },
            {
                "name": "Subtraction: R[7] = R[5] - R[6]",
                "max_points": 10,
                "points": 10 if sub_pass else 0,
                "output": (
                    "Passed."
                    if sub_pass
                    else "Missing the required subtraction test."
                )
            },
            {
                "name": "XOR: R[12] = R[10] ^ R[11]",
                "max_points": 10,
                "points": 10 if xor_pass else 0,
                "output": (
                    "Passed."
                    if xor_pass
                    else "Missing the required XOR test."
                )
            },
            {
                "name": "AND: R[13] = R[10] & R[4]",
                "max_points": 10,
                "points": 10 if and_pass else 0,
                "output": "Passed." if and_pass else "Missing the required AND test."
            },
            {
                "name": "NOR: R[6] = ~(R[7] | R[5])",
                "max_points": 10,
                "points": 10 if nor_pass else 0,
                "output": "Passed." if nor_pass else "Missing the required NOR test."
            },
            {
                "name": "Undefined operation: alu_op = 000 with wr_enable = 0",
                "max_points": 10,
                "points": 10 if no_write_pass else 0,
                "output": (
                    "Passed."
                    if no_write_pass
                    else "Missing an undefined operation with alu_op = 000 and wr_enable = 0."
                )
            }
        ]

        earned = sum(test["points"] for test in tests)

        result = {
            "score": earned / TOTAL_POINTS,
            "tests": tests
        }

        print(json.dumps(result))


if __name__ == "__main__":
    main()