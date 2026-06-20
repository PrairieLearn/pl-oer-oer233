from __future__ import division
import os
import re
from utils import file_paths, proxy


class OutputLines(object):

    def __init__(self, lines, regex):
        self.lines = lines.rstrip('\n').split('\n')
        self.regex = regex
        self.index = 0

    def find(self, test_time):
        while True:
            if self.index >= len(self.lines):
                return None

            line = self.lines[self.index]
            self.index += 1
            match = self.regex.match(line)
            print(match)
            if not match:
                continue

            line_time = match.group(1)
            if line_time < test_time:
                continue
            elif line_time == test_time:
                return match
            else:
                self.index -= 1  # repeat line next time
                return None


def grade(config, netid, assignment_directory):
    tester_name = 'timer'
    grader_messages = config['grader_messages']

    files_directory = os.path.join(config['config_directory'], 'files')
    ours = file_paths.get_file_path(files_directory)
    theirs = file_paths.get_file_path(assignment_directory)
    tester_path = theirs(tester_name)

    compile_command = [
        'iverilog',
        '-Wall',
        '-o', tester_path,
        ours('mips_defines.v'),
        ours('modules.v'),
        theirs('timer.v'),
        ours('timer_tb.v'),
    ]
    print(" ".join(compile_command))
    compile_process = proxy.execute(compile_command, stderr=proxy.PIPE)
    if compile_process['returncode'] != 0:
        message = grader_messages['compilation_fail'][:-1]
        message += grader_messages["format_error"](compile_process["stderr"]) + "\n"
        return 0, message

    regex = re.compile(r'time = (\w+) (TimerInterrupt = (\w) TimerAddress = (\w) cycle = (\w+))')
    tests = [

		('0', 'initial reset', ('x', '0', 'z')),
		('5', 'initial reset', ('0', '0', 'z')),
		('10', 'reading cycle', ('0', '1', '0')),
		('15', 'reading cycle', ('0', '1', '1')),
		('25', 'reading cycle', ('0', '1', '2')),
		('35', 'reading cycle', ('0', '1', '3')),
		('45', 'reading cycle', ('0', '1', '4')),
		('50', 'requesting interrupt', ('0', '1', 'z')),
		('60', 'reading cycle', ('0', '1', '5')),
		('65', 'reading cycle', ('0', '1', '6')),
		('75', 'raising interrupt', ('1', '1', '7')),
		('85', 'raising interrupt', ('1', '1', '8')),
		('95', 'raising interrupt', ('1', '1', '9')),
		('100', 'acknowledging interrupt', ('1', '1', 'z')),
		('105', 'acknowledged interrupt', ('0', '1', 'z')),
		('130', 'requesting interrupt', ('0', '1', '12')),
		('135', 'overwriting previous request', ('0', '1', '13')),
		('145', 'raising interrupt', ('1', '1', '14')),
		('150', 'acknowledging interrupt', ('1', '1', 'z')),
		('155', 'acknowledged interrupt', ('0', '1', 'z')),
		('160', 'reading cycle', ('0', '1', '15')),
		('165', 'reading cycle', ('0', '1', '16')),
		('170', 'reading from non-time address', ('0', '0', 'z')),
		('190', 'request a time interrupt', ('0', '1', 'z')),
		('200', 'resetting again ...', ('0', '1', '19')),
		('205', 'reset', ('0', '1', '0')),
		('215', 'reset', ('0', '1', '1')),
		('225', 'reset', ('0', '1', '2')),
		('235', 'reset', ('0', '1', '3')),
    ]

    run_process = proxy.execute([tester_path], stdout=proxy.PIPE, timeout=8)
    if run_process['returncode'] != 0:
        return 0, grader_messages['execution_fail']
    student_lines = OutputLines(run_process['stdout'], regex)

    correct = 0
    messages = ''
    for test_time, test_name, expected_output in tests:
        line_match = student_lines.find(test_time)
        if not line_match:
            messages += grader_messages['failed_test'].format(test_name=test_name)
            messages += grader_messages['student_output'].format(student_output='no output')
            continue

        test_output = line_match.group(2)
        actual_output = line_match.group(3, 4, 5)
        if expected_output == actual_output:
            correct += 1
            messages += grader_messages['passed_test'].format(test_name=test_name)
        else:
            messages += grader_messages['failed_test'].format(test_name=test_name)
            messages += grader_messages['student_output'].format(student_output=test_output)

    os.remove(tester_path)
    score = correct / len(tests)
    return score, messages
