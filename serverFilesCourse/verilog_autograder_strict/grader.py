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
    num_chars_input = data["correct_answers"]["num_chars_input"] 

    #determine the file name of the circuit being tested. If none defined by problem, default to circuit (i.e., circuit.v is the file being graded)
    if "filename" in data["correct_answers"]:
        file_to_run = data["correct_answers"]["filename"]
    else:
        file_to_run = 'circuit'

    ######################################
    ### CHECK FOR FORBIDDEN KEYWORDS ###
    ######################################
    # List of Verilog files to check (use the dynamic filename)
    graded_files = ['{}.v'.format(file_to_run)]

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

    ours_compile_command = ['iverilog', '-Wall', '-o', 'ours_{}'.format(file_to_run), '{}_sol.v'.format(file_to_run), 'ours_{}_tb.v'.format(file_to_run)]
    student_compile_command = ['iverilog', '-Wall', '-o', file_to_run, '{}.v'.format(file_to_run), 'ours_{}_tb.v'.format(file_to_run)]

    if "dependencies" in data["correct_answers"]:
        ours_compile_command.append(data["correct_answers"]["dependencies"])
        student_compile_command.append(data["correct_answers"]["dependencies"])    

    # Attempt to compile our code
    try:
        sp.check_output(ours_compile_command, stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation failed; \'iverilog\' exited with error code {0}\n Contact Instructor'.format(e.returncode), e.output)
        return

    # Attempt to compile student code
    try:
        sp.check_output(student_compile_command, stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    # Student code compiled successfully!


    # make sure the resulting executables are there
    if not path.isfile('ours_{}'.format(file_to_run)):
        error('solution test execution failed', output)
        return

    if not path.isfile(file_to_run):
        error('test execution failed', output)
        return

    # try running the resulting verilog executables
    try:
        desired_output = sp.check_output('./ours_{}'.format(file_to_run)) # , stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        desired_output = e.output
        pass
    desired_output = desired_output.decode('UTF-8')
    desired_lines = desired_output.split('\n')

    try:
        student_output = sp.check_output('./{}'.format(file_to_run)) # , stderr=sp.STDOUT)
        points = 100
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        student_output = e.output
        pass
    student_output = student_output.decode('UTF-8').splitlines()
    student_lines = [line for line in student_output if '$finish called' not in line]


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
    # desired_lines = data["correct_answers"]["output"]

    # compare each line of the student output with the corresponding line of the desired output
    test_results = []
    total_points = 0
    earned_points = 0
    num_errors = 0
    for index, desired_line in enumerate(desired_lines):
        if len(desired_line) < num_chars_input:
            continue    

        student_line = student_lines[index]
        name = desired_line[:num_chars_input]
        weight = 1
        if student_line != desired_line:
            num_errors += 1
        score = weight if student_line == desired_line else 0
        output = 'desired: %s, your answer: %s' % (desired_line[num_chars_input:], student_line[num_chars_input:])
        earned_points += score
        total_points += weight
        append_test(test_results, name, weight, score, output)


    grading_result['tests'] = test_results
    grading_result['succeeded'] = True
    # grading_result['score'] = earned_points / float(total_points)
    if num_errors == 0:
        grading_result['score'] = 1.0
    elif num_errors == 1:
        grading_result['score'] = 0.75
    elif num_errors == 2:
        grading_result['score'] = 0.5
    elif num_errors == 3:
        grading_result['score'] = 0.25
    else:
        grading_result['score'] = 0

    print(json.dumps(grading_result))


if __name__ == '__main__':
    main()
