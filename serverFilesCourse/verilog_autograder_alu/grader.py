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
    num_chars_input1 = 44
    num_chars_input32 = 51

    ######################################
    ### CHECK FOR FORBIDDEN KEYWORDS ###
    ######################################
    # List of Verilog files to check
    graded_files = ['alu1.v', 'alu32.v']

    # Check all Verilog files for disallowed constructs
    check_result = check_verilog_submissions(graded_files)
    if not check_result['is_valid']:
        # Build grading result with violation flags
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

    # Attempt to compile alu1 student code
    try:
        sp.check_output(['iverilog', '-Wall', '-o', 'alu1', 'alu1.v', 'alu1_tb.v'], stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation of alu1 failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    #Attempt to compile alu32 student code
    try:
        sp.check_output(['iverilog', '-Wall', '-o', 'alu32', 'alu32.v', 'alu32_tb.v'], stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation of alu32 failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    # Student code compiled successfully!


    # make sure the resulting executable is there
    if not path.isfile('alu1'):
        error('test execution of alu1 failed', output)
        return

    if not path.isfile('alu32'):
        error('test execution of alu32 failed', output)
        return

    # try running the resulting verilog executable
    try:
        student_output1 = sp.check_output('./alu1') # , stderr=sp.STDOUT)
        points = 100
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        student_output1 = e.output
        pass
    student_output1 = student_output1.decode('UTF-8')
    student_lines1 = student_output1.split('\n')

    try:
        student_output32 = sp.check_output('./alu32') # , stderr=sp.STDOUT)
        points = 100
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        student_output32 = e.output
        pass
    
    student_output32 = student_output32.decode('UTF-8').splitlines()
    student_lines32 = [line for line in student_output32 if '$finish called' not in line]

#    regex = re.compile(r'(in = (\w)) (out = (\w))')
#    correct_output = {
#        ('0'): ('1'),
#        ('1'): ('0'),
#    }

   
#    eprint(os.getcwd())
#    eprint(student_output)    
#    success()
#    return

    # read the output file to get the desired output
#    try:
#        with open ("output", "r") as infile:
#            desired_output = infile.read()
##            eprint("desired output")
##            eprint(desired_output)
#    except sp.CalledProcessError as e:
#        error('Failed to read desired output; Internal error (with error code {0})'.format(e.returncode), e.output)
#        return
#    desired_lines = desired_output.split('\n')
    desired_lines1 = data["correct_answers"]["output1"]
    desired_lines32 = data["correct_answers"]["output32"]

    # compare each line of the student output with the corresponding line of the desired output
    test_results = []
    total_points = 0
    earned_points = 0
    test_num = 0
    for index, desired_line1 in enumerate(desired_lines1):
        if len(desired_line1) < num_chars_input1:
            continue    

        student_line1 = student_lines1[index]
        #name = 'alu1 test case {}'.format(test_num)
        name = desired_line1[:num_chars_input1]
        weight = 1
        score = weight if student_line1 == desired_line1 else 0
        output = 'desired: %s, your answer: %s' % (desired_line1[num_chars_input1:], student_line1[num_chars_input1:])
        earned_points += score
        total_points += weight
        test_num += 1
        ### Comment out the following line to remove informative grading
        append_test(test_results, name, weight, score, output)
    ### Uncomment the following line to remove informative grading
    #append_test(test_results, 'alu1 test cases', 20, earned_points / float(total_points) * 20,'') # provide only summed points for all test cases

    test_num = 0
    for index, desired_line32 in enumerate(desired_lines32):
        if len(desired_line32) < num_chars_input32:
            continue    

        student_line32 = student_lines32[index]
        ### Uncomment the following line to remove informative grading
        #name = 'alu32 test case {}'.format(test_num) desired_line32[:num_chars_input32]
        ### Comment out the following line to remove informative grading
        name = desired_line32[:num_chars_input32]
        weight = 6
        score = weight if student_line32 == desired_line32 else 0
        output = 'desired: %s, your answer: %s' % (desired_line32[num_chars_input32:], student_line32[num_chars_input32:])
        earned_points += score
        total_points += weight
        test_num += 1
        append_test(test_results, name, weight, score, output)


    grading_result['tests'] = test_results
    grading_result['succeeded'] = True
    grading_result['score'] = earned_points / float(total_points)
    print(json.dumps(grading_result))


if __name__ == '__main__':
    main()
