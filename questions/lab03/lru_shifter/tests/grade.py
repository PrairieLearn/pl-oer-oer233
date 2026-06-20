import os
from test import runProcess
from json import dumps
from verilog_grading_utils import check_verilog_submissions

def main():
    ######################################
    ### CHECK FOR FORBIDDEN KEYWORDS ###
    ######################################
    # List of Verilog files to check
    graded_files = ['lru_shifter.v', 'lru_shifter_tb.v']

    # Check all Verilog files for disallowed constructs
    check_result = check_verilog_submissions(graded_files)
    if not check_result['is_valid']:
        # Build grading result with violation flags
        output = {}
        output['gradable'] = False
        output['score'] = 0.0
        output['message'] = check_result['error_message']
        output['localparam_violation'] = check_result['localparam_violation']
        output['named_port_mapping_violation'] = check_result['named_port_mapping_violation']
        output['timescale_violation'] = check_result['timescale_violation']
        output['include_violation'] = check_result['include_violation']
        output['generate_violation'] = check_result['generate_violation']
        output['always_violation'] = check_result['always_violation']
        output['conditional_violation'] = check_result['conditional_violation']
        output['case_violation'] = check_result['case_violation']
        output['tests'] = []

        print(dumps(output))
        return

    executable_name = 'lru_shifter_exe'

    student_file = "lru_shifter.v"
    solution_file = "lru_shifter_sol.v"
    additional_files = ['component_lib.v']

    # compilation check
    compile_command = [
            'iverilog',
            '-o', executable_name]
    compile_command += additional_files

    # A list of test sets. Using test sets since the points for a test are dependent on each other. Look at attached doc file for that.
    # The format of each element in this list is as follows
    # [ Max Points for test set,
    #  Test Case 1->  [ Test case description, testbench file, expected output, points for test],
    #  Test Case 2-> ...
    #  ]
    # If checking for more than 1 line in output, simply separate different lines with a \n character. The lines need not necessarily
    # be consecutive but they must be in order.

    # testFileAndOuputs = [
    #         ("Trivial", 6),
    #         ("Odd length", 8),
    #         ("Even length", 8),
    #         ("Not palindrome", 8),
    #         ("All registers", 10),
    #         ("Base equal ending", 10),
    #         ("Reset mid run", 10),
    #         ("Change base end mid run", 10),
    #         ("Subsequent runs", 10)
    #     ]

    tests = [
            {
                "name" : "Test 1",
                "testbench": "lru_shifter_left_tb.v",
                "description": "Test 1",
                "points": 5
            },
            {
                "name" : "Test 2",
                "testbench": "lru_shifter_0_tb.v",
                "description": "Test 2",
                "points": 10
            },
            {
                "name" : "Test 3",
                "testbench": "lru_shifter_1_tb.v",
                "description": "Test 3",
                "points": 10
            },
            {
                "name" : "Test 4",
                "testbench": "lru_shifter_2_tb.v",
                "description": "Test 4",
                "points": 10
            },
            {
                "name" : "Test 5",
                "testbench": "lru_shifter_3_tb.v",
                "description": "Test 5",
                "points": 10
            },
            {
                "name" : "Test 6",
                "testbench": "lru_shifter_all_tb.v",
                "description": "Test 6",
                "points": 15
            }
        ]

    total_score = 0
    total_max_points = 0
    test_results = []
    gradable = True
    for t in tests:
        # Go through each testset
        out = {}
        out['name'] = t['name']
        out['max_points'] = t['points']
        total_max_points += t['points']

        # Compile with the current test's testbench
        compile_command.append(t['testbench'])
        compile_command.append(student_file)
        compile_process = runProcess(compile_command, 8)
        # print(" ".join(compile_command))
        if compile_process['returncode'] != 0:
            out['points'] = 0
            out['message'] = "Status: " + 'Compilation Failed' + '\n\n' + compile_process['stderr']
            gradable = False
            test_results = [out]
            break
        # Remove it from compile command to prepare for next test
        compile_command = compile_command[:-1]

        student_output = runProcess(['./' + executable_name], 8)['stdout']
        os.remove(executable_name)

        # Compile golden file
        compile_command.append(solution_file)
        compile_process = runProcess(compile_command, 8)
        compile_command = compile_command[:-2]
        expected_output = runProcess(['./' + executable_name], 8)['stdout']

        os.remove(executable_name)

        # Compare
        expected_lines = expected_output.split("\n")
        expected_lines = expected_lines[1:]
        student_output_lines = student_output.split("\n")

        # skip initial undefined values
        if ("x" in student_output_lines[0]):
            student_output_lines = student_output_lines[1:]

        current_s_index = 0
        failed = False

        for el in expected_lines:
            found = False
            for sl in student_output_lines[current_s_index:]:
                # print (el + "==" + sl)
                if el == sl:
                    found = True
                    current_s_index +=1
                    break

            if found == False:
                failed = True
                break

            if current_s_index >= len(student_output_lines):
                break

        if failed:
            out['points'] = 0
            out['message'] = "Test Description: " + t['description'] + '\n\n' + "Status: " + 'Test Failed' + '\n\n' + 'Please see the Friendly advice section for hints about things you should test locally.'
            test_results.append(out)
        else:
            out['points'] = t['points']
            total_score += t['points']
            out['message'] = "Test Description: " + t['description'] + '\n\n' + "Status: " + 'Test Passed'
            test_results.append(out)

        # # Correct way of doing this but people got butthurt
        # if (student_output_lines == expected_lines):
        #     out_message += grader_messages["passed_test"].format(test_name=test_description)
        #     score += test_score
        # # elif (student_output_lines == partial_credit_expected_lines):
        # #     out_message += grader_messages["partial_passed_test"].format(test_name=test_description,
        # #                                                             message="(Incorrectly set done to 0 without getting a go signal)")
        # #     score += 0.5*test_score
        # else:
        #     #print (netid, test_description, student_output.replace("\n","\t"))
        #     out_message += grader_messages["failed_test"].format(test_name=test_description)

    output = {}
    output["tests"] = test_results
    output["gradable"] = gradable
    output["score"] = total_score / total_max_points

    print(dumps(output))

if __name__ == "__main__":
    main()
