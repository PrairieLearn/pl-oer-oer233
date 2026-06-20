from __future__ import division
import os
from utils import file_paths, proxy


def grade(config, netid, assignment_directory):
    tester_name = 'machine'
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
        ours('rom.v'),
        ours('timer.v'),
        ours('cp0.v'),
        theirs('machine.v'),
        ours('machine_tb.v'),
    ]
    compile_process = proxy.execute(compile_command, stderr=proxy.PIPE)
    if compile_process['returncode'] != 0:
        message = grader_messages['compilation_fail'][:-1]
        message += grader_messages["format_error"](compile_process["stderr"]) + "\n"
        return 0, message

    tests = [
        ('timer read', 4, 3, 1),

        ('control flow', 1, 1, 1 / 24),
        ('control flow', 7, 7, 1 / 24),
        ('control flow', 8, 8, 1 / 24),
        ('control flow', 9, 9, 1 / 24),
        ('control flow', 10, 10, 1 / 24),
        ('control flow', 11, 11, 1 / 24),
        ('control flow', 12, 12, 1 / 24),
        ('control flow', 13, 13, 1 / 24),
        ('control flow', 14, 14, 1 / 24),
        ('control flow', 15, 15, 1 / 24),
        ('control flow', 16, 16, 1 / 24),
        ('control flow', 17, 17, 1 / 24),
        ('control flow', 18, 18, 1 / 24),
        ('control flow', 19, 19, 1 / 24),
        ('control flow', 20, 20, 1 / 24),
        ('control flow', 21, 21, 1 / 24),
        ('control flow', 22, 22, 1 / 24),
        ('control flow', 23, 23, 1 / 24),
        ('control flow', 24, 24, 1 / 24),
        ('control flow', 25, 25, 1 / 24),
        ('control flow', 28, 28, 1 / 24),
        ('control flow', 29, 29, 1 / 24),
        ('control flow', 30, 30, 1 / 24),
        ('control flow', 31, 31, 1 / 24),

        ('interrupt handling', 26, 0xffff006c, 1 / 2),
        ('interrupt handling', 27, 0xffff006c, 1 / 2),
    ]

    run_command = [tester_path, '+' + ours('memory')]
    run_process = proxy.execute(run_command, stdout=proxy.PIPE, timeout=8)
    if run_process['returncode'] != 0:
        return 0, grader_messages['execution_fail']

    student_output = run_process['stdout']
    student_registers = student_output.rstrip('\n').split('\n')

    score = 0
    max_score = 0
    messages = ''
    for test_name, test_register, expected_value, points in tests:
        max_score += points
        actual_value = student_registers[test_register]
        if hexify(expected_value) == actual_value:
            score += points
            messages += grader_messages['passed_test'].format(
                test_name=test_name)
        else:
            messages += grader_messages['failed_test'].format(
                test_name=test_name)
            messages += grader_messages['student_output'].format(
                student_output=actual_value)

    os.remove(tester_path)
    return score / max_score, messages


def hexify(value):
    if value < 0:
        value += 1 << 32
    return '0x{:08x}'.format(value)
