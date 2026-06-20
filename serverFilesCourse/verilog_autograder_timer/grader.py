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
    num_chars_input = 1 # data["correct_answers"]["num_chars_input"]

    ######################################
    ### CHECK FOR FORBIDDEN KEYWORDS ###
    ######################################
    # List of Verilog files to check
    graded_files = ['timer.v']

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

    # Attempt to compile student code
    try:
        sp.check_output(['iverilog', '-Wall', '-o', 'timer', 'mips_defines.v', 'modules.v', 'timer.v', 'timer_ours_tb.v'], stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    # Student code compiled successfully!


    # make sure the resulting executable is there
    if not path.isfile('timer'):
        error('test execution failed', output)
        return

    # try running the resulting verilog executable
    try:
        student_output = sp.check_output('./{}'.format('timer')) # , stderr=sp.STDOUT)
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
    output = []
    output.append("time = 0 TimerInterrupt = x TimerAddress = 0 cycle = z")
    output.append("time = 5 TimerInterrupt = 0 TimerAddress = 0 cycle = z")
    output.append("time = 10 TimerInterrupt = 0 TimerAddress = 1 cycle = 0")
    output.append("time = 15 TimerInterrupt = 0 TimerAddress = 1 cycle = 1")
    output.append("time = 25 TimerInterrupt = 0 TimerAddress = 1 cycle = 2")
    output.append("time = 35 TimerInterrupt = 0 TimerAddress = 1 cycle = 3")
    output.append("time = 45 TimerInterrupt = 0 TimerAddress = 1 cycle = 4")
    output.append("time = 50 TimerInterrupt = 0 TimerAddress = 1 cycle = z")
    output.append("time = 60 TimerInterrupt = 0 TimerAddress = 1 cycle = 5")
    output.append("time = 65 TimerInterrupt = 0 TimerAddress = 1 cycle = 6")
    output.append("time = 75 TimerInterrupt = 1 TimerAddress = 1 cycle = 7")
    output.append("time = 85 TimerInterrupt = 1 TimerAddress = 1 cycle = 8")
    output.append("time = 95 TimerInterrupt = 1 TimerAddress = 1 cycle = 9")
    output.append("time = 100 TimerInterrupt = 1 TimerAddress = 1 cycle = z")
    output.append("time = 105 TimerInterrupt = 0 TimerAddress = 1 cycle = z")
    output.append("time = 130 TimerInterrupt = 0 TimerAddress = 1 cycle = 12")
    output.append("time = 135 TimerInterrupt = 0 TimerAddress = 1 cycle = 13")
    output.append("time = 145 TimerInterrupt = 1 TimerAddress = 1 cycle = 14")
    output.append("time = 150 TimerInterrupt = 1 TimerAddress = 1 cycle = z")
    output.append("time = 155 TimerInterrupt = 0 TimerAddress = 1 cycle = z")
    output.append("time = 160 TimerInterrupt = 0 TimerAddress = 1 cycle = 15")
    output.append("time = 165 TimerInterrupt = 0 TimerAddress = 1 cycle = 16")
    output.append("time = 170 TimerInterrupt = 0 TimerAddress = 0 cycle = z")
    output.append("time = 190 TimerInterrupt = 0 TimerAddress = 1 cycle = z")
    output.append("time = 200 TimerInterrupt = 0 TimerAddress = 1 cycle = 19")
    output.append("time = 205 TimerInterrupt = 0 TimerAddress = 1 cycle = 0")
    output.append("time = 215 TimerInterrupt = 0 TimerAddress = 1 cycle = 1")
    output.append("time = 225 TimerInterrupt = 0 TimerAddress = 1 cycle = 2")
    output.append("time = 235 TimerInterrupt = 0 TimerAddress = 1 cycle = 3")
    desired_lines = output # data["correct_answers"]["output"]

    s_lines = len(student_lines)-1
    d_lines = len(desired_lines)
    if d_lines >= s_lines:
        msg = 'Expected ' + str(d_lines) + ' lines of output, received ' + str(s_lines) + ' lines of output'
        unexpected(msg, student_output)
        return 

    tests = [
        'initial reset',
        'initial reset',
        'reading cycle',
        'reading cycle',
        'reading cycle',
        'reading cycle',
        'reading cycle',
        'requesting interrupt',
        'reading cycle',
        'reading cycle',
        'raising interrupt',
        'raising interrupt',
        'raising interrupt',
        'acknowledging interrupt',
        'acknowledged interrupt',
        'requesting interrupt',
        'overwriting previous request',
        'raising interrupt',
        'acknowledging interrupt',
        'acknowledged interrupt',
        'reading cycle',
        'reading cycle',
        'reading from non-time address',
        'request a time interrupt',
        'resetting again ...',
        'reset',
        'reset',
        'reset',
        'reset'
    ]

    # compare each line of the student output with the corresponding line of the desired output
    test_results = []
    total_points = 0
    earned_points = 0
    testcase = 0
    for index, desired_line in enumerate(desired_lines):
        if len(desired_line) < num_chars_input:
            continue    

        student_line = student_lines[index]
        # Comment out to make informative
        # name = 'Test Case {}'.format(testcase)
        # Uncoment to make informative
        name = tests[index]
        weight = 1
        score = weight if student_line == desired_line else 0
        # Comment out to make informative
        # output = 'correct output' if score else 'your output does not match the desired output' 
        # Uncomment to make informative
        output = 'desired: %s, your answer: %s' % (desired_line, student_line)
        earned_points += score
        total_points += weight
        append_test(test_results, name, weight, score, output)
        testcase += 1


    grading_result['tests'] = test_results
    grading_result['succeeded'] = True
    grading_result['score'] = earned_points / float(total_points)
    print(json.dumps(grading_result))


if __name__ == '__main__':
    main()
