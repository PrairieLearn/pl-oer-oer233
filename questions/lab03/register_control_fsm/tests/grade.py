import grade_register
import grade_reg_writer
from json import dumps
from verilog_grading_utils import check_verilog_submissions

def main():
    ######################################
    ### CHECK FOR FORBIDDEN KEYWORDS ###
    ######################################
    # List of Verilog files to check
    graded_files = ['register.v', 'reg_writer.v']

    # Exclude given code modules from checking
    # register.v contains dffe module which is given code with allowed always@ statements
    excluded_modules = {
        'register.v': ['dffe']
    }

    # Check all Verilog files for disallowed constructs
    check_result = check_verilog_submissions(graded_files, excluded_modules)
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

    scores = grade_register.grade()
    scores += grade_reg_writer.grade()

    tests = []
    gradable = True
    total_points = 0
    final_score = 0

    failed_compilation_tests = []
    for s in scores:
        if s['status'] == 'Compilation Failed':
            gradable = False
            failed_compilation_tests.append(s)

    if gradable:
        for s in scores:
            out = {}
            out['name'] = s['name']
            out['max_points'] = s['max_points']
            total_points += s['max_points']
            out['points'] = s['points']
            final_score += s['points']
            out['message'] = "Test Description: " + s['description'] + '\n\n' + "Status: " + s['status'] + '\n\n' + s['message']
            if s['status'] == 'Compilation Failed':
                gradable = False
            tests.append(out)

        output = {}
        output["tests"] = tests
        output["gradable"] = gradable
        output["score"] = final_score / total_points

    else:
        for s in failed_compilation_tests:
            out = {}
            out['name'] = s['name']
            out['max_points'] = s['max_points']
            out['points'] = s['points']
            out['message'] = "Status: " + s['status'] + '\n\n' + s['message']
            tests.append(out)
        output = {}
        output["tests"] = tests
        output["gradable"] = gradable
        output["score"] = 0

    print(dumps(output))
    return


if __name__ == "__main__":
    main()
