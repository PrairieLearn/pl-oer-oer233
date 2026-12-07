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
    num_chars_input = 32 # data["correct_answers"]["num_chars_input"] 

    #determine the file name of the circuit being tested. If none defined by problem, default to circuit (i.e., circuit.v is the file being graded)
    if "filename" in data["correct_answers"]:
        file_to_run = data["correct_answers"]["filename"]
    else:
        file_to_run = 'circuit'
    to_compile = '{}.v'.format(file_to_run)
    testbench = '{}_tb.v'.format(file_to_run)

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

    # Attempt to compile student code
    try:
        sp.check_output(['iverilog', '-Wall', '-o', file_to_run, 'mips_defines.v', '{}.v'.format(file_to_run), 'ours_{}_tb.v'.format(file_to_run)], stderr=sp.STDOUT)
    except sp.CalledProcessError as e:
        # Compilation failed :(
        error('Compilation failed; \'iverilog\' exited with error code {0}'.format(e.returncode), e.output)
        return

    # Student code compiled successfully!


    # make sure the resulting executable is there
    if not path.isfile(file_to_run):
        error('test execution failed', output)
        return

    # try running the resulting verilog executable
    try:
        student_output = sp.check_output('./{}'.format(file_to_run)) # , stderr=sp.STDOUT)
        points = 100
    except sp.CalledProcessError as e:
        # will throw this error even if runs correctly but if not all tests pass
        student_output = e.output
        pass
    student_output = student_output.decode('UTF-8')
    student_lines = [line for line in student_output.splitlines() if '$finish called' not in line]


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
    # OLD INSTRUCTIONS
    output.append("opcode = 20 funct = 20 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1") #0
    output.append("opcode = 00 funct = 20 zero = 0 alu_op = 010 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 08 funct = 20 zero = 0 alu_op = 010 rd_src = 1 alu_src2 = 01 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 00 funct = 22 zero = 0 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 22 funct = 22 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1") 
    output.append("opcode = 00 funct = 24 zero = 0 alu_op = 100 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #5
    output.append("opcode = 0c funct = 24 zero = 0 alu_op = 100 rd_src = 1 alu_src2 = 10 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 00 funct = 25 zero = 0 alu_op = 101 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 0d funct = 25 zero = 0 alu_op = 101 rd_src = 1 alu_src2 = 10 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 25 funct = 25 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1") 
    output.append("opcode = 00 funct = 27 zero = 0 alu_op = 110 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #10
    output.append("opcode = 27 funct = 27 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1")
    output.append("opcode = 00 funct = 26 zero = 0 alu_op = 111 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 26 funct = 26 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1")
    output.append("opcode = 0e funct = 26 zero = 0 alu_op = 111 rd_src = 1 alu_src2 = 10 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") 
    ## LAB 5 INSTRUCTIONS
    output.append("opcode = 05 funct = 26 zero = 1 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #15
    output.append("opcode = 05 funct = 26 zero = 0 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 01 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0")
    output.append("opcode = 04 funct = 26 zero = 0 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0")
    output.append("opcode = 04 funct = 26 zero = 1 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 01 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0")
    output.append("opcode = 02 funct = 26 zero = 1 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 10 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") 
    output.append("opcode = 00 funct = 08 zero = 1 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 11 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #20
    output.append("opcode = 0f funct = 08 zero = 1 alu_op = 000 rd_src = 1 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 1 writeenable = 1 except = 0")
    output.append("opcode = 00 funct = 2a zero = 1 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 1 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 23 funct = 2a zero = 1 alu_op = 010 rd_src = 1 alu_src2 = 01 control_type = 00 mem_read = 1 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
    output.append("opcode = 24 funct = 2a zero = 1 alu_op = 010 rd_src = 1 alu_src2 = 01 control_type = 00 mem_read = 1 byte_load = 1 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") 
    output.append("opcode = 2b funct = 2a zero = 1 alu_op = 010 rd_src = 0 alu_src2 = 01 control_type = 00 mem_read = 0 byte_load = 0 word_we = 1 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #25
    output.append("opcode = 28 funct = 2a zero = 1 alu_op = 010 rd_src = 0 alu_src2 = 01 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 1 slt = 0 lui = 0 writeenable = 0 except = 0")

    desired_lines = output # data["correct_answers"]["output"]

    s_lines = len(student_lines)-1
    d_lines = len(desired_lines) - 1
    if d_lines != s_lines:
        msg = 'Expected ' + str(d_lines) + ' lines of output, received ' + str(s_lines) + ' lines of output'
        unexpected(msg, student_output)
        return 

    # compare each line of the student output with the corresponding line of the desired output
    test_results = []
    total_points = 0
    earned_points = 0
    testcase = 0
    for index, desired_line in enumerate(desired_lines):
        if len(desired_line) < num_chars_input:
            continue    

        student_line = student_lines[index]
        name = 'Test Case {}'.format(testcase)
        # name = desired_line[:num_chars_input]
        weight = 1
        score = weight if student_line == desired_line else 0
        output = 'correct output' if score else 'your output does not match the desired output' 
        # output = 'desired: %s, your answer: %s' % (desired_line[num_chars_input:], student_line[num_chars_input:])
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
