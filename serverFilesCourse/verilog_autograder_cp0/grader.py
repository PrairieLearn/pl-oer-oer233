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
    graded_files = ['cp0.v']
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

    #################
    ### Grade cp0 ###
    #################

    # Attempt to compile student code
    try:
        sp.check_output(['iverilog', '-Wall', '-o', 'cp0', 'mips_defines.v', 'modules.v', 'mux_lib.v', 'cp0.v', 'cp0_ours_tb.v'], stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    # Student code compiled successfully!


    # make sure the resulting executable is there
    if not path.isfile('cp0'):
        error('test execution failed', output)
        return

    # try running the resulting verilog executable
    try:
        student_output = sp.check_output('./cp0') # , stderr=sp.STDOUT)
        points = 100
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        student_output = e.output
        pass
    student_output = student_output.decode('UTF-8').splitlines()
    student_lines = [line for line in student_output if '$finish called' not in line]

    # EXPECTED OUTPUT
    output = []

    # output.append("At time =   0, regnum =  0 wr_data = 0x00000000 next_pc = 0x00000000 TimerInterrupt = 0 MTC0 = 0 ERET = 0 rd_data = 0x00000000 EPC = 0xxxxxxxxx TakenInterrupt = 0")
    output.append("At time =   5, regnum =  0 wr_data = 0x00000000 next_pc = 0x00000000 TimerInterrupt = 0 MTC0 = 0 ERET = 0 rd_data = 0x00000000 EPC = 0x00000000 TakenInterrupt = 0")
    # output.append("At time =  10, regnum = 12 wr_data = 0xffffffff next_pc = 0x00000000 TimerInterrupt = 0 MTC0 = 1 ERET = 0 rd_data = 0x00000000 EPC = 0x00000000 TakenInterrupt = 0")
    output.append("At time =  15, regnum = 12 wr_data = 0xffffffff next_pc = 0x00000000 TimerInterrupt = 0 MTC0 = 1 ERET = 0 rd_data = 0x0000ff01 EPC = 0x00000000 TakenInterrupt = 0")
    # output.append("At time =  20, regnum = 12 wr_data = 0xffffffff next_pc = 0x00000000 TimerInterrupt = 0 MTC0 = 0 ERET = 0 rd_data = 0x0000ff01 EPC = 0x00000000 TakenInterrupt = 0")
    output.append("At time =  30, regnum = 12 wr_data = 0xffffffff next_pc = 0x00100004 TimerInterrupt = 1 MTC0 = 0 ERET = 0 rd_data = 0x0000ff01 EPC = 0x00000000 TakenInterrupt = 1")
    output.append("At time =  35, regnum = 12 wr_data = 0xffffffff next_pc = 0x00100004 TimerInterrupt = 1 MTC0 = 0 ERET = 0 rd_data = 0x0000ff03 EPC = 0x00100004 TakenInterrupt = 0")
    # output.append("At time =  40, regnum = 12 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 0 ERET = 0 rd_data = 0x0000ff03 EPC = 0x00100004 TakenInterrupt = 0")
    output.append("At time =  50, regnum = 14 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 0 ERET = 0 rd_data = 0x00400010 EPC = 0x00100004 TakenInterrupt = 0")
    output.append("At time =  60, regnum = 13 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 0 ERET = 0 rd_data = 0x00008000 EPC = 0x00100004 TakenInterrupt = 0")
    # output.append("At time =  70, regnum = 13 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 0 ERET = 1 rd_data = 0x00000000 EPC = 0x00100004 TakenInterrupt = 0")
    output.append("At time =  80, regnum = 12 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 0 ERET = 1 rd_data = 0x0000ff01 EPC = 0x00100004 TakenInterrupt = 0")
    output.append("At time =  90, regnum = 13 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 0 ERET = 1 rd_data = 0x00000000 EPC = 0x00100004 TakenInterrupt = 0")
    output.append("At time = 100, regnum = 14 wr_data = 0x00400020 next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 1 ERET = 1 rd_data = 0x00400010 EPC = 0x00100004 TakenInterrupt = 0")
    output.append("At time = 105, regnum = 14 wr_data = 0x00400020 next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 1 ERET = 1 rd_data = 0x00400020 EPC = 0x00100008 TakenInterrupt = 0")
    # output.append("At time = 110, regnum = 14 wr_data = 0x00400020 next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 0 ERET = 1 rd_data = 0x00400020 EPC = 0x00100008 TakenInterrupt = 0")
    output.append("At time = 120, regnum = 12 wr_data = 0xfffffffe next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 1 ERET = 1 rd_data = 0x0000ff01 EPC = 0x00100008 TakenInterrupt = 0")
    output.append("At time = 125, regnum = 12 wr_data = 0xfffffffe next_pc = 0x00100008 TimerInterrupt = 0 MTC0 = 1 ERET = 1 rd_data = 0x0000ff00 EPC = 0x00100008 TakenInterrupt = 0")
    # output.append("At time = 130, regnum = 12 wr_data = 0xfffffffe next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 0 ERET = 1 rd_data = 0x0000ff00 EPC = 0x00100008 TakenInterrupt = 0")
    # output.append("At time = 140, regnum = 12 wr_data = 0xffff7fff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 1 ERET = 1 rd_data = 0x0000ff00 EPC = 0x00100008 TakenInterrupt = 0")
    output.append("At time = 145, regnum = 12 wr_data = 0xffff7fff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 1 ERET = 1 rd_data = 0x00007f01 EPC = 0x00100008 TakenInterrupt = 0")
    # output.append("At time = 150, regnum = 12 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 1 ERET = 1 rd_data = 0x00007f01 EPC = 0x00100008 TakenInterrupt = 0")
    output.append("At time = 155, regnum = 12 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 1 ERET = 1 rd_data = 0x0000ff01 EPC = 0x00100008 TakenInterrupt = 1")
    output.append("At time = 165, regnum = 12 wr_data = 0xffffffff next_pc = 0x00100008 TimerInterrupt = 1 MTC0 = 1 ERET = 1 rd_data = 0x00000000 EPC = 0x00000000 TakenInterrupt = 0")

    desired_lines = output # data["correct_answers"]["output"]

    s_lines = len(student_lines)-1
    d_lines = len(desired_lines)
    if d_lines >= s_lines:
        msg = 'Expected ' + str(d_lines) + ' lines of output, received ' + str(s_lines) + ' lines of output'
        unexpected(msg, student_output)
        return 

    cp0_tests = [
        {'time':'5', 'test_name':'reset', 'rd_data':'0x00000000', 'EPC':'0x00000000', 'interrupt':'0', 'points': 2},
        {'time':'15', 'test_name':'write status register', 'rd_data':'0x0000ff01', 'EPC':'0x00000000', 'interrupt':'0', 'points': 3},
        {'time':'30', 'test_name':'take timer interrupt', 'rd_data':'0x0000ff01', 'EPC':'0x00000000', 'interrupt':'1', 'points': 3},
        {'time':'35', 'test_name':'stop taking after cycle', 'rd_data':'0x0000ff03', 'EPC':'0x00100004', 'interrupt':'0', 'points': 2},
        {'time':'50', 'test_name':'read EPC', 'rd_data':'0x00400010', 'EPC':'0x00100004', 'interrupt':'0', 'points': 2},
        {'time':'60', 'test_name':'read cause register', 'rd_data':'0x00008000', 'EPC':'0x00100004', 'interrupt':'0', 'points': 3},
        {'time':'80', 'test_name':'eret clears exception level', 'rd_data':'0x0000ff01', 'EPC':'0x00100004', 'interrupt':'0', 'points': 2},
        {'time':'90', 'test_name':'eret clears cause register', 'rd_data':'0x00000000', 'EPC':'0x00100004', 'interrupt':'0', 'points': 2},
        {'time':'100', 'test_name':'write EPC', 'rd_data':'0x00400010', 'EPC':'0x00100004', 'interrupt':'0', 'points': 3},
        {'time':'105', 'test_name':'read EPC', 'rd_data':'0x00400020', 'EPC':'0x00100008', 'interrupt':'0', 'points': 2},
        {'time':'120', 'test_name':'disable interrupts', 'rd_data':'0x0000ff01', 'EPC':'0x00100008', 'interrupt':'0', 'points': 2},
        {'time':'125', 'test_name':'disable interrupts', 'rd_data':'0x0000ff00', 'EPC':'0x00100008', 'interrupt':'0', 'points': 2},
        {'time':'145', 'test_name':'enable interrupts', 'rd_data':'0x00007f01', 'EPC':'0x00100008', 'interrupt':'0', 'points': 2},
        {'time':'155', 'test_name':'enable timer interrupts', 'rd_data':'0x0000ff01', 'EPC':'0x00100008', 'interrupt':'1', 'points': 3},
        {'time':'165', 'test_name':'reset', 'rd_data':'0x00000000', 'EPC':'0x00000000', 'interrupt':'0', 'points': 2},
    ]

    # compare each line of the student output with the corresponding line of the desired output
    test_results = []
    total_points = 0
    earned_points = 0
    testcase = 0
    match_cp0_time = 0
    lines_checked = 0
    for test in cp0_tests:
        while str(match_cp0_time) != test['time']:
            if len(student_lines) > lines_checked:
                student_line = student_lines[lines_checked]
                desired_line = desired_lines[testcase]
                line = parse_line(student_line)
                lines_checked += 1
                match_cp0_time = line['time']
            else:
                grading_result = {}
                grading_result['succeeded'] = False
                grading_result['score'] = 0.0
                grading_result['message'] = 'Student solution did not run the expected number of cycles or values did not change as expected'
                grading_result['output'] = str(student_lines)
                print(json.dumps(grading_result))
                return

        if test['rd_data'] == line['rd_data'] and test['EPC'] == line['EPC'] and test['interrupt'] == line["interrupt"]:
            score = test['points']
        else:
            score = 0

        # Comment out for informative grader
        name = 'CP0 Test Case {}'.format(testcase)
        # Uncomment for informative grader
        # name = 'CP0 Test case: ' + test['test_name']
        weight = test['points']

        # Comment out for informative grader
        if score == 0:
            output = 'your output does not match the desired output' 
        else:
            output = 'correct output'
        # Uncomment for informative grader
        # output = 'expected: %s,\nreceived: %s' % (desired_line, student_line)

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
