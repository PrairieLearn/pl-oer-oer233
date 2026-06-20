from __future__ import division
import os
import re
from utils import proxy, file_paths


def grade(config, netid, assignment_directory):
    grader_messages = config['grader_messages']

    grader_messages = config['grader_messages']

    tester_name = 'mv_mult'
    files_directory = os.path.join(config['config_directory'])
    ours = file_paths.get_file_path(files_directory)
    theirs = file_paths.get_file_path(assignment_directory)
    tester_path = theirs(tester_name)

    # The real Makefile uses g++, since clang++ breaks on EWS with 3.9,
    # but when grading on our own machines, it's not broken and more
    # consistent.
    compile_command = [
        'clang++',
        '-Wall',
        '-g',
        '-msse',
        '-mfpmath=sse',
        '-O2',
        '-include', ours('mv-mult.h'),
        '-o', tester_path,
        ours('mv-mult-main.cpp'),
        theirs('mv-mult.cpp')
    ]

    compile_process = proxy.execute(compile_command, stderr=proxy.PIPE)
    if compile_process['returncode'] != 0:
        return 0, grader_messages['compilation_fail'].format(test_name=compile_process['stderr'].split('\n'))

    scalar_regex = re.compile(r'Scalar version: 1000000 iterations, (\d*) usec')
    vector_regex = re.compile(r'Vector version: 1000000 iterations, (\d*) usec')
    accuracy_regex = re.compile(r'Accuracy: (\d)')

    run_process = proxy.execute([tester_path], stdout=proxy.PIPE, timeout=8)
    if run_process['returncode'] != 0:
        if os.path.exists(tester_path):
            os.remove(tester_path)
        return 0, grader_messages['execution_fail'].format(test_name='Error Code : ' + str(run_process['returncode']))
    student_output = run_process['stdout'].split('\n')

    try:
        scalar = int(scalar_regex.match(student_output[0]).groups()[0])
        vector = int(vector_regex.match(student_output[1]).groups()[0])
        accuracy = int(accuracy_regex.match(student_output[2]).groups()[0])
    except:
        if os.path.exists(tester_path):
            os.remove(tester_path)
        return 0, grader_messages['execution_fail']

    score = 0
    message = ''

    if accuracy == 0:
        score = 0
        message = grader_messages['failed_test'].format(test_name='Result not accurate')
    elif vector * 3 < scalar:
        score = 1
        message = grader_messages['passed_test'].format(test_name='Achieved ~4x speedup')
    else:
        score = 0
        message = grader_messages['failed_test'].format(test_name='Did not achieve ~4x speedup')

    if os.path.exists(tester_path):
        os.remove(tester_path)

    return score, message
