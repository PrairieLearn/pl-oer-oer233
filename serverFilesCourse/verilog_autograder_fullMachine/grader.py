import subprocess as sp
import sys
import os
import re
import json
import xml.etree.ElementTree as ET
import os.path as path
from verilog_grading_utils import check_verilog_submissions


#def print_stderr(message):
#    print(message, file=sys.stderr)
#    sys.stderr.flush()

def print_registers(outputs, msg):
    grading_result = {}
    grading_result['succeeded'] = False
    grading_result['score'] = 0.0
    grading_result['message'] = msg
    grading_result['output'] = outputs
    print(json.dumps(grading_result))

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

    ######################################
    ### CHECK FOR FORBIDDEN KEYWORDS ###
    ######################################
    # List of Verilog files to check
    graded_files = ['full_machine.v', 'decoder.v']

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

    ######################################
    ### EXPECTED OUTPUTS OF TEST CASES ###
    ######################################
    # ('test case name', reg, value, weight, credit (0) or extra credit (1))

    non_control_flow_tests = [
        ('add', 10, 256, 2, 0),
        ('addu', 31, 256, 2, 0),
        ('sub', 11, 254, 2, 0),
        ('and', 12, 0x55, 2, 0),
        ('or', 13, 0xff, 2, 0),
        ('nor', 14, 0xffffffff, 2, 0),
        ('xor', 15, 0x55, 2, 0),
        ('addi', 16, 0, 2, 0),
        ('addiu', 25, 260, 2, 0),
        ('andi', 17, 5, 2, 0),
        ('ori', 18, 0xfa, 2, 0),
        ('xori', 19, 0x7f00, 2, 0),

        ('lui', 20, 0xdead0000, 3, 0),
        ('slt less than', 21, 1, 2, 0),
        ('slt equal', 22, 0, 2, 0),
        ('slt greater than', 23, 0, 2, 0),
        ('lbu', 24, 0x0d, 2, 0),
        # ('lbu', 25, 0xf0, 1 / 4, 0),
        ('lbu', 26, 0xad, 2, 0),
        ('lbu', 27, 0xba, 2, 0),
        ('lw', 28, 0xbaadf00d, 6, 0),
        ('sb', 30, 0xaa5501ff, 6, 0),

        ('slt extra credit greater than', 8, 0, 2.5, 1),
        ('slt extra credit less than', 9, 1, 2.5, 1),
    ]
    j_tests = [
        ('j', 16, 16, 6, 0),
    ]
    jr_tests = [
        ('jr', 16, 16, 6, 0),
    ]
    beq_tests = [
        ('beq taken', 16, 16, 3, 0),
        ('beq not taken', 17, 17, 3, 0),
    ]
    bne_tests = [
        ('bne taken', 16, 16, 3, 0),
        ('bne not taken', 17, 17, 3, 0),
    ]
    addm_tests = [
        ('addm', 31, 128, 5, 0),
    ]
    tests = [non_control_flow_tests, j_tests, jr_tests, beq_tests, bne_tests, addm_tests]

    test_names = ['non_control_flow', 'j', 'jr', 'beq', 'bne', 'addm']

    try:
        with open ("../data/data.json", "r") as infile:
            data_json = infile.read()
            # eprint(data_json)
            data = json.loads(data_json)
    except sp.CalledProcessError as e:
        error('Failed to read data.json; Internal error (with error code {0})'.format(e.returncode), e.output)
        return

    ######################################
    ### COMPILE AND RUN EACH TEST CASE ###
    ######################################
    outputs = [] # Contains one set of student register outputs per list element
    garbage = ''
    msg = ''
    for test_name in test_names:
        # Attempt to compile student code

        if test_name == 'addm':
            try:
                sp.check_output(['iverilog', '-Wall', '-o', 'full_machine', 'alu32.v', 'mips_defines.v', 'decoder.v', 'mux_lib.v', 'rf.v', '{}_rom.v'.format(test_name), 'full_machine.v', 'full_machine_ours_tb.v'], stderr=sp.STDOUT)
            except sp.CalledProcessError as e:
                # Compilation failed :(
                error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
                return
        else:
            try:
                sp.check_output(['iverilog', '-Wall', '-o', 'full_machine', 'alu32.v', 'mips_defines.v', 'decoder_ours.v', 'mux_lib.v', 'rf.v', '{}_rom.v'.format(test_name), 'full_machine.v', 'full_machine_ours_tb.v'], stderr=sp.STDOUT)
            except sp.CalledProcessError as e:
                # Compilation failed :(
                error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
                return

        # Student code compiled successfully!

        # make sure the resulting executable is there
        if not path.isfile('full_machine'):
            error('test execution failed', output)
            return

        # try running the resulting verilog executable
        try:
            student_output = sp.check_output('./full_machine') # , stderr=sp.STDOUT)
            error_output = student_output
            points = 100
        except sp.CalledProcessError as e:
            # will throw this error even if runs correctly but if not all tests pass
            student_output = e.output
            error_output = student_output
            pass
        student_output = student_output.decode('UTF-8').splitlines()
        student_registers = [line for line in student_output if '$finish called' not in line]
        
        ### CODE FOR DEBUGGING ###
        # msg += test_name + "\n"
        # if student_registers != None:
        #    for i in student_registers:
        #        msg += i + '\n'
        #else:
        #    msg += "fail"

    #print_registers(msg,garbage)
    #return

        if len(student_registers) < 32:
            error_text('test execution failed', 'test bench failed to print all registers')
            return

        student_registers = student_registers[-32:]
        outputs.append(student_registers)

        
    #################################
    ### CONSTRUCT GRADER FEEDBACK ###
    #################################

    scores = [0, 0]
    max_scores = [0, 0]

    test_results = []
    for test_collection, student_registers in zip(tests, outputs):
        grade_test_cases(test_collection, scores, max_scores, student_registers, test_results)

    # weights = [1, 0.05 / 0.8]
    # score = sum(score / max_score * weight for score, max_score, weight in zip(scores, max_scores, weights))

    #print_registers(str(scores[0]) + ' ' + str(scores[1]) + ' ' + str(max_scores[0]) + ' ' + str(max_scores[1]),'msg')
    grading_result['tests'] = test_results
    grading_result['succeeded'] = True
    grading_result['score'] = (scores[0]+scores[1])/(max_scores[0]+max_scores[1])
    print(json.dumps(grading_result))

    
def grade_test_cases(tests, scores, max_scores, student_registers, test_results):

    for test_name, test_register, expected_value, points, credit_mode in tests:
        max_scores[credit_mode] += points
        actual_value = student_registers[test_register]
        
        
        if credit_mode == 0:
            # Comment out for informative grading
            name = 'Regular Credit'# + '{}'.format(str(test_name))
            # Comment out for uninformative grading
            # name = 'Regular Credit: ' + str(test_name) + ":\t" + str(actual_value) + "\t" + str(expected_value)
        else:
            # Comment out for informative grading
            name = 'Extra Credit'# + '{}'.format(str(test_name))
            # Comment out for uninformative grading
            # name = 'Extra Credit Credit: ' + str(test_name) + ":\t" + str(actual_value) + "\t" + str(expected_value)
        
        weight = points
        
        # Comment out for uninformative grading
        # output = 'desired: %s, your answer: %s' % (hexify(expected_value), actual_value) # 'correct output' if score else 'your output does not match the desired output' #  

        if hexify(expected_value) == actual_value:
            scores[credit_mode] += points
            output = "correct output"
        else:
            points = 0
            output = "your output does not match the desired output"
        append_test(test_results, name, weight, points, output)

def hexify(value):
    if value < 0:
        value += 1 << 32
    return '0x{:08x}'.format(value)

# def compile_and_run(test_name):

if __name__ == '__main__':
    main()
