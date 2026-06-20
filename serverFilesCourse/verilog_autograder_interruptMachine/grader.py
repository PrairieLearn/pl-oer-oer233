import subprocess as sp
import sys
import os
import re
import json
import xml.etree.ElementTree as ET
import os.path as path
from verilog_grading_utils import check_verilog_submissions

def eprint(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)

#def print_stderr(message):
#    print(message, file=sys.stderr)
#    sys.stderr.flush()

def parse_line(line):
    important_stuff = {}
    important_stuff['time'] = line[9:13].strip(' ')
    important_stuff['rd_data'] = line[116:126]
    important_stuff['EPC'] = line[133:143]
    important_stuff['interrupt'] = line[161:162]

    return important_stuff

def hexify(value):
    if value < 0:
        value += 1 << 32
    return '0x{:08x}'.format(value)

def error(msg, output): 
    grading_result = {}
    grading_result['succeeded'] = False
    grading_result['score'] = 0.0
    grading_result['message'] = msg
    grading_result['output'] = output.decode('utf-8')
    print(json.dumps(grading_result))

def unexpected(msg, output): 
    grading_result = {}
    grading_result['succeeded'] = False
    grading_result['score'] = 0.0
    grading_result['message'] = msg + '. Cannot proceed with more detailed grading'
    grading_result['output'] = output
    print(json.dumps(grading_result))

def success(): 
    grading_result = {}
    grading_result['succeeded'] = True
    grading_result['score'] = 1.0
    grading_result['message'] = 'Dummy success message'
    grading_result['output'] = 'Dummy success message, also'
    grading_result['tests'] = [{"output": "output", "max_points": 1, "points": 1, "name": "name"}]
    print(json.dumps(grading_result))

def append_test(test_results, name, weight, score, output):
    results = {}
    results['name'] = name
    results['max_points'] = weight
    results['points'] = score
    results['output'] = output  #.decode('utf-8')
    test_results.append(results)

def main():
    grading_result = {}

    # read the data.json file to get the length in characters of the output that specifies the input values
    try:
        with open ("../data/data.json", "r") as infile:
            data_json = infile.read()
            # eprint(data_json)
            data = json.loads(data_json)
    except sp.CalledProcessError as e:
        error('Failed to read data.json; Internal error (with error code {0})'.format(e.returncode), e.output)
        return

    ######################################
    ### CHECK FOR FORBIDDEN KEYWORDS ###
    ######################################
    graded_files = ['machine.v']
    check_result = check_verilog_submissions(graded_files)
    if not check_result['is_valid']:
        grading_result = {}
        grading_result['succeeded'] = False
        grading_result['score'] = 0.0
        grading_result['message'] = check_result['error_message']
        grading_result['output'] = ''
        grading_result['localparam_violation'] = check_result['localparam_violation']
        grading_result['named_port_mapping_violation'] = check_result['named_port_mapping_violation']
        grading_result['timescale_violation'] = check_result['timescale_violation']
        grading_result['include_violation'] = check_result['include_violation']
        grading_result['generate_violation'] = check_result['generate_violation']
        grading_result['always_violation'] = check_result['always_violation']
        grading_result['conditional_violation'] = check_result['conditional_violation']
        grading_result['case_violation'] = check_result['case_violation']
        print(json.dumps(grading_result))
        return

    #####################
    ### Grade machine ###
    #####################

    # Attempt to compile student code
    try:
        sp.check_output(['iverilog', '-Wall', '-o', 'machine', 'mips_defines.v', 'modules.v', 'mux_lib.v', 'rom.v', 'timer.v', 'cp0_sol.v', 'machine.v', 'machine_ours_tb.v'], stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    # Student code compiled successfully!


    # make sure the resulting executable is there
    if not path.isfile('machine'):
        error('test execution failed', output)
        return

    # try running the resulting verilog executable
    try:
        student_output = sp.check_output('./machine') # , stderr=sp.STDOUT)
        points = 100
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        student_output = e.output
        pass
    student_output = student_output.decode('UTF-8').splitlines()
    student_lines = [line for line in student_output if '$finish called' not in line]

    machine_tests = [
        ('timer read', 4, 3, 11),

        ('control flow', 1, 1, 0.5),
        ('control flow', 7, 7, 0.5),
        ('control flow', 8, 8, 0.5),
        ('control flow', 9, 9, 0.5),
        ('control flow', 10, 10, 0.5),
        ('control flow', 11, 11, 0.5),
        ('control flow', 12, 12, 0.5),
        ('control flow', 13, 13, 0.5),
        ('control flow', 14, 14, 0.5),
        ('control flow', 15, 15, 0.5),
        ('control flow', 16, 16, 0.5),
        ('control flow', 17, 17, 0.5),
        ('control flow', 18, 18, 0.5),
        ('control flow', 19, 19, 0.5),
        ('control flow', 20, 20, 0.5),
        ('control flow', 21, 21, 0.5),
        ('control flow', 22, 22, 0.5),
        ('control flow', 23, 23, 0.5),
        ('control flow', 24, 24, 0.5),
        ('control flow', 25, 25, 0.5),
        ('control flow', 28, 28, 0.5),
        ('control flow', 29, 29, 0.5),
        ('control flow', 30, 30, 0.5),
        ('control flow', 31, 31, 0.5),

        ('interrupt handling', 26, 0xffff006c, 6),
        ('interrupt handling', 27, 0xffff006c, 6),
    ]

    testcase_points = [
        {'name':'timer read', 'points':0, 'max':11, 'message':''},
        {'name':'control flow', 'points':0, 'max':12, 'message':''}, 
        {'name':'interrupt handling', 'points':0, 'max':12, 'message':''},
    ]

    earned_points = 0
    total_points = 0
    score = 0
    max_score = 0
    test_results = []
    for test_name, test_register, expected_value, points in machine_tests:
        max_score += points
        if len(student_lines) < 32:
            grading_result = {}
            grading_result['succeeded'] = False
            grading_result['score'] = 0.0
            grading_result['message'] = 'Simulation terminated early for unknown reason'
            grading_result['output'] = str(student_lines)
            print(json.dumps(grading_result))
            return            
        else:
            actual_value = student_lines[test_register]
            if hexify(expected_value) == actual_value:
                for testcase in testcase_points:
                    if testcase['name'] == test_name:
                        testcase['points'] += points

    for testcase in testcase_points:
        name = 'Machine test case: ' + testcase['name']
        score = testcase['points']
        weight = testcase['max']
        if score == weight:
            output = 'Passed'
        else:
            output = 'Failed one or more {} test cases'.format(testcase['name'])
        earned_points += score
        total_points += weight
        append_test(test_results, name, weight, score, output)


    grading_result['tests'] = test_results
    grading_result['succeeded'] = True
    grading_result['score'] = earned_points / float(total_points)
    print(json.dumps(grading_result))


if __name__ == '__main__':
    main()
