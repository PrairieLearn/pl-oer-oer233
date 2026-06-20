import subprocess as sp
import sys
import os
import shutil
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

def get_student_output(test_name):

    os.rename('{}.data.dat'.format(test_name), 'memory.data.dat')
    os.rename('{}.text.dat'.format(test_name), 'memory.text.dat')

    student_data = {}
    # Attempt to compile student code
    try:
        sp.check_output(['iverilog', '-Wall', '-o', 'machine', 'rom.v', 'mips_defines.v', 'mux_lib.v', 'modules.v', 'pipelined_machine.v', 'pipelined_machine_ours_tb.v'], stderr=sp.STDOUT)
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

    student_data['test'] = test_name
    student_data['lines'] = student_lines

    os.rename('memory.data.dat', '{}.data.dat'.format(test_name))
    os.rename('memory.text.dat', '{}.text.dat'.format(test_name))

    return student_data


def hexify(value):
    if value < 0:
        value += 1 << 32
    return '0x{:08x}'.format(value)

def status_check(msg): 
    grading_result = {}
    grading_result['succeeded'] = False
    grading_result['score'] = 0.0
    grading_result['output'] = msg
    print(json.dumps(grading_result))


def error(msg, output): 
    grading_result = {}
    grading_result['succeeded'] = False
    grading_result['score'] = 0.0
    grading_result['message'] = msg
    grading_result['output'] = output.decode('utf-8')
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
    graded_files = ['pipelined_machine.v']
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

    student_outputs = []

    for test_name in ['no_hazards_or_flushing', 'forwarding', 'flushing', 'stalling', 'pipeline_test']:
        student_output = get_student_output(test_name)
        student_outputs.append(student_output)

    correct_answers = {
        'no_hazards_or_flushing': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '2',
            '8': '1279',
            '9': '100',
            '10': '1',
            '11': '1279',
            '12': '0',
            '13': '236',
            '14': '1',
            '268500992': '1279',
            '268500996': '255',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'forwarding': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '101',
            '8': '1125',
            '9': '455',
            '10': '456',
            '11': '256',
            '12': '256',
            '13': '0',
            '268500992': '1',
            '268500996': '256',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'flushing': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '2',
            '8': '1279',
            '9': '100',
            '10': '0',
            '11': '236',
            '12': '1',
            '13': '1',
            '14': '100',
            '15': '1279',
            '268500992': '1',
            '268500996': '1',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'stalling': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '256',
            '5': '1024',
            '6': '1279',
            '7': '100',
            '8': '1025',
            '9': '200',
            '10': '1',
            '268500992': '1',
            '268500996': '255',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'pipeline_test': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '200',
            '8': '200',
            '9': '769',
            '10': '300',
            '11': '44',
            '12': '1',
            '13': '0',
            '14': '1068',
            '15': '44',
            '16': '0',
            '17': '201',
            '268500992': '44',
            '268500996': '200',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
    }

    reg_regex = re.compile(r'reg=\s*(\d+)\s+value=\s*(\d+)')
    mem_regex = re.compile(r'mem=\s*(\d+)\s+value=\s*(\d+)')

    earned_points = 0
    total_points = 0

    test_results = []
    for test in student_outputs:
        student_lines = test['lines']
        test_name = test['test']

        test_max_points = 0
        test_points = 0
        message = ''
        correct_answer = correct_answers[test_name]
        for line in student_lines:
            regex_match = reg_regex.match(line)
            if not regex_match:
                regex_match = mem_regex.match(line)
                if not regex_match:
                    continue
    
            register, student_output = regex_match.group(1), regex_match.group(2)

            if register in correct_answer:
                test_max_points += 1
                if int(register) < 33:
                    error_msg = 'Failed: ' + test_name + ' register ' + str(register) + '\n'
                else:
                    error_msg = 'Failed: ' + test_name + ' writing to memory address ' + str(register) + '\n'

                if correct_answer[register] == student_output:
                    test_points += 1
                else:
                    message += error_msg

        # status_check('made it here')

        name = 'Machine test case: ' + test_name
        weight = 20
        if test_points == test_max_points:
            output = 'Passed'
        else:
            output = message #'Failed one or more {} test cases'.format(test_name)
        score = weight * test_points / float(test_max_points)
        earned_points += score
        total_points += weight
        append_test(test_results, name, weight, score, output)


    grading_result['tests'] = test_results
    grading_result['succeeded'] = True
    grading_result['score'] = earned_points / float(total_points)
    print(json.dumps(grading_result))

if __name__ == '__main__':
    main()
    