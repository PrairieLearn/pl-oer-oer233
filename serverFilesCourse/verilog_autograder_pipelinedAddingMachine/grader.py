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
    important_stuff['time'] = line[23:25].strip(' ')
    important_stuff['index'] = line[40:48]
    important_stuff['out'] = line[53:61]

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
    graded_files = ['pipelined_adding_machine.v']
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
        sp.check_output(['iverilog', '-Wall', '-o', 'pipelined_adding_machine', 'am_rom.v', 'mips_defines.v', 'modules.v', 'pipelined_adding_machine.v', 'adding_machine_ours_tb.v'], stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    output = []

    output.append("time=                   0 reset=1 index=xxxxxxxx out=xxxxxxxx")
    output.append("time=                   1 reset=1 index=00000000 out=00000000")
    output.append("time=                  12 reset=0 index=00000000 out=00000000")
    output.append("time=                  13 reset=0 index=00000001 out=00000000")
    output.append("time=                  15 reset=0 index=00000002 out=00000002")
    output.append("time=                  17 reset=0 index=00000003 out=00000006")
    output.append("time=                  19 reset=0 index=00000004 out=0000000e")
    output.append("time=                  21 reset=0 index=00000005 out=00000016")
    output.append("time=                  23 reset=0 index=00000006 out=00000026")
    output.append("time=                  25 reset=0 index=00000007 out=00000046")
    output.append("time=                  27 reset=0 index=00000008 out=00000086")
    output.append("time=                  29 reset=0 index=00000009 out=00000106")
    output.append("time=                  31 reset=0 index=0000000a out=00000106")
    output.append("time=                  33 reset=0 index=0000000b out=00000106")
    output.append("time=                  35 reset=0 index=0000000c out=00000107")
    output.append("time=                  37 reset=0 index=0000000d out=00000107")
    output.append("time=                  39 reset=0 index=0000000e out=00000107")
    output.append("time=                  41 reset=0 index=0000000f out=00000107")
    output.append("time=                  43 reset=0 index=00000010 out=00000107")
    output.append("time=                  45 reset=0 index=00000011 out=00000107")
    output.append("time=                  47 reset=1 index=00000000 out=00000000")


    # make sure the resulting executable is there
    if not path.isfile('pipelined_adding_machine'):
        error('test execution failed', output)
        return

    # try running the resulting verilog executable
    try:
        student_output = sp.check_output('./pipelined_adding_machine') # , stderr=sp.STDOUT)
        points = 100
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        student_output = e.output
        pass
    student_output = student_output.decode('UTF-8').splitlines()
    student_lines = [line for line in student_output if '$finish called' not in line]

    if len(student_lines) < 19:
        grading_result = {}
        grading_result['succeeded'] = False
        grading_result['score'] = 0.0
        grading_result['message'] = 'Simulation terminated early for unknown reason'
        grading_result['output'] = str(student_lines)
        print(json.dumps(grading_result))
        return            

    # Student code compiled successfully!
    correct_answers = [
        {'time':'12', 'index':'00000000', 'out':'00000000', 'points':1},
        {'time':'13', 'index':'00000001', 'out':'00000000', 'points':1},
        {'time':'15', 'index':'00000002', 'out':'00000002', 'points':1},
        {'time':'17', 'index':'00000003', 'out':'00000006', 'points':1},
        {'time':'19', 'index':'00000004', 'out':'0000000e', 'points':1},
        {'time':'21', 'index':'00000005', 'out':'00000016', 'points':1},
        {'time':'23', 'index':'00000006', 'out':'00000026', 'points':1},
        {'time':'25', 'index':'00000007', 'out':'00000046', 'points':1},
        {'time':'27', 'index':'00000008', 'out':'00000086', 'points':1},
        {'time':'29', 'index':'00000009', 'out':'00000106', 'points':1},
        {'time':'31', 'index':'0000000a', 'out':'00000106', 'points':1},
        {'time':'33', 'index':'0000000b', 'out':'00000106', 'points':1},
        {'time':'35', 'index':'0000000c', 'out':'00000107', 'points':1},
        {'time':'37', 'index':'0000000d', 'out':'00000107', 'points':1},
        {'time':'39', 'index':'0000000e', 'out':'00000107', 'points':1},
        {'time':'41', 'index':'0000000f', 'out':'00000107', 'points':1},
        {'time':'43', 'index':'00000010', 'out':'00000107', 'points':1},
        {'time':'45', 'index':'00000011', 'out':'00000107', 'points':1},
        {'time':'47', 'index':'00000000', 'out':'00000000', 'points':1},
    ]

    earned_points = 0
    total_points = 0
    student_index = 0
    score = 0
    max_score = 0
    testcase = 0
    test_results = []
    for desired_line in correct_answers:
        student_line = parse_line(student_lines[student_index])
        while student_line['time'] != desired_line['time']:
            student_index += 1
            if student_index >= len(student_lines):
                grading_result = {}
                grading_result['succeeded'] = False
                grading_result['score'] = 0.0
                grading_result['message'] = 'Submitted simulation changes values at different times than expected'
                grading_result['output'] = str(student_lines)
                print(json.dumps(grading_result))
                return            
            else:
                student_line = parse_line(student_lines[student_index])

        name = 'Test case {}'.format(testcase)
        if student_line['index'] == desired_line['index'] and student_line['out'] == desired_line['out']:
            score = desired_line['points']
            output = 'Passed'
        else:
            score = 0
            output = 'Your output does not match the desired output'
            # output = 'desired: time: {}, index: {}, out: {}   your answer: time: {}, index: {}, out: {}'.format(desired_line['time'], desired_line['index'], desired_line['out'], student_line['time'], student_line['index'], student_line['out'])
        weight = desired_line['points']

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
