from __future__ import division
import os
import re
from utils import proxy, file_paths
import sys

import hashlib


def get_image_hash(image):
    try:
        with open(image, 'rb') as f:
            data = bytearray(f.read())
        return data
    except:
        return image


def remove_obj_files(tester_path):
    for each in [tester_path, 'mandelbrot-vector.bmp']:
        if os.path.exists(each):
            os.remove(each)


def grade(config, netid, assignment_directory):
    tester_name = 'mandelbrot'
    grader_messages = config['grader_messages']

    files_directory = os.path.join(config['config_directory'])
    ours = file_paths.get_file_path(files_directory)
    theirs = file_paths.get_file_path(assignment_directory)
    tester_path = theirs(tester_name)

    score = 0
    message = ''

    # The real Makefile uses g++, since clang++ breaks on EWS with 3.9,
    # but when grading on our own machines, it's not broken and more
    # consistent.
    compile_command = [
        'g++',
        '-Wall',
        '-g',
        '-msse',
        '-mfpmath=sse',
        '-O2',
        '-F' + ours(''),
        '-include', ours('bmp.h'),
        '-include', ours('mandelbrot.h'),
        ours('mandelbrot-main.cpp'),
        ours('bmp.cpp'),
        theirs('mandelbrot.cpp'),
        '-o', tester_path
    ]

    # print(' '.join(compile_command));

    compile_process = proxy.execute(compile_command, stderr=proxy.PIPE)
    if compile_process['returncode'] != 0:
        return 0, grader_messages['compilation_fail'].format(test_name=compile_process['stderr'].split('\n'))

    scalar_regex = re.compile(r'Scalar version: 10 iterations, (\d*) usec')
    vector_regex = re.compile(r'Vector version: 10 iterations, (\d*) usec')

    run_process = proxy.execute([tester_path], stdout=proxy.PIPE, timeout=60)
    if run_process['returncode'] != 0:
        return 0, grader_messages['execution_fail'].format(test_name='Error Code : ' + str(run_process['returncode']))
    student_output = run_process['stdout'].split('\n')

    try:
        scalar = int(scalar_regex.match(student_output[0]).groups()[0])
        vector = int(vector_regex.match(student_output[1]).groups()[0])
    except:
        remove_obj_files(tester_path)
        return 0, grader_messages['execution_fail']

    correct_image = get_image_hash(ours('mandelbrot-sol.bmp'))
    student_image = get_image_hash(theirs('mandelbrot-vector.bmp'))

    if correct_image != student_image:
        score = 0
        message = grader_messages['failed_test'].format(test_name='Result not accurate')
        # print("Correct image")
    elif vector * 3 < scalar:
        score = 1
        message = grader_messages['passed_test'].format(test_name='Achieved ~4x speedup')
        # print("Good speedup: " + str(vector) + " vs " + str(scalar))
    else:
        score = 0
        message = grader_messages['failed_test'].format(test_name='Did not achieve ~4x speedup')
        # print("Bad speedup: " + str(vector) + " vs " + str(scalar))

    remove_obj_files(tester_path)

    return score, message
