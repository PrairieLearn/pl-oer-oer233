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
            # print(match)
            if not match:
                continue

            line_time = match.group(1)
            # print(line_time)
            if line_time < test_time:
                continue
            elif line_time == test_time:
                return match
            else:
                self.index -= 1  # repeat line next time
                return None


def grade(config, netid, assignment_directory):
    tester_name = 'cp0'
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
        ours('mux_lib.v'),
        theirs('cp0.v'),
        ours('cp0_tb.v'),
    ]
    compile_process = proxy.execute(compile_command, stderr=proxy.PIPE)
    if compile_process['returncode'] != 0:
        message = grader_messages['compilation_fail'][:-1]
        message += grader_messages["format_error"](compile_process["stderr"]) + "\n"
        return 0, message

    regex = re.compile(r'.*time\s+(\w+).*(rd_data = (\w+) EPC = (\w+) TakenInterrupt = (\w))')
    tests = [
        ('5', 'reset', ('0x00000000', '0x00000000', '0')),
        ('15', 'write status register', ('0x0000ff01', '0x00000000', '0')),
        ('30', 'take timer interrupt', ('0x0000ff01', '0x00000000', '1')),
        ('35', 'stop taking after cycle', ('0x0000ff03', '0x00100004', '0')),
        ('50', 'read EPC', ('0x00400010', '0x00100004', '0')),
        ('60', 'read cause register', ('0x00008000', '0x00100004', '0')),
        ('80', 'eret clears exception level', ('0x0000ff01', '0x00100004', '0')),
        ('90', 'eret clears cause register', ('0x00000000', '0x00100004', '0')),
        ('100', 'write EPC', ('0x00400010', '0x00100004', '0')),
        ('105', 'read EPC', ('0x00400020', '0x00100008', '0')),
        ('120', 'disable interrupts', ('0x0000ff01', '0x00100008', '0')),
        ('125', 'disable interrupts', ('0x0000ff00', '0x00100008', '0')),
        ('145', 'enable interrupts', ('0x00007f01', '0x00100008', '0')),
        ('155', 'enable timer interrupts', ('0x0000ff01', '0x00100008', '1')),
        ('165', 'reset', ('0x00000000', '0x00000000', '0')),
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
