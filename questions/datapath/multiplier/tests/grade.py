import os
import re
from subprocess import Popen, PIPE, TimeoutExpired
from json import dumps
from verilog_grading_utils import check_verilog_submissions

REQUIRED_COMPONENTS = {
    'left_shifter': 1,
    'right_shifter': 1,
    'mux2': 2,
    'alu': 1,
    'register': 3,
    'isZero': 1,
    'multiplier_control': 1
}

def run_process(arguments, timeout=8):
    process = Popen(arguments, stdout=PIPE, stderr=PIPE)

    try:
        stdout, stderr = process.communicate(timeout=timeout)
    except TimeoutExpired:
        process.kill()
        stdout, stderr = process.communicate()
        return {
            'returncode': -1,
            'stdout': stdout.decode('utf-8', errors='replace'),
            'stderr': stderr.decode('utf-8', errors='replace'),
            'timed_out': True
        }

    return {
        'returncode': process.returncode,
        'stdout': stdout.decode('utf-8', errors='replace'),
        'stderr': stderr.decode('utf-8', errors='replace'),
        'timed_out': False
    }

def check_elaborated_components(executable_name):
    try:
        with open(executable_name, 'r', errors='replace') as executable_file:
            elaborated_design = executable_file.read()
    except OSError as error:
        return 'Unable to inspect compiled design: {0}'.format(error)

    missing_components = []
    for component, required_count in REQUIRED_COMPONENTS.items():
        scope_pattern = (
            r'\.scope module,\s+"[^"]+"\s+"' +
            re.escape(component) + r'"'
        )
        instance_count = len(re.findall(scope_pattern, elaborated_design))
        if instance_count < required_count:
            missing_components.append(
                '{0} ({1}/{2})'.format(component, instance_count, required_count)
            )

    if missing_components:
        return 'Missing required component instances: ' + ', '.join(missing_components)

    return ''

def normalize_trace(output):
    trace = [
        line.strip() for line in output.splitlines()
        if line.strip().startswith('time=')
    ]

    while trace and re.search(r'=\s*[xz](?:,|$)', trace[0], re.IGNORECASE):
        trace = trace[1:]

    return trace

def print_grader_error(message):
    print(dumps({
        'tests': [],
        'gradable': False,
        'score': 0.0,
        'message': message
    }))

def main():
    graded_files = ['multiplier.v']
    check_result = check_verilog_submissions(graded_files)
    if not check_result['is_valid']:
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

    executable_name = 'multiplier_exe'

    student_file = "multiplier.v"
    solution_file = "multiplier_sol.v"
    additional_files = ['component_lib.v']

    # Hidden test cases and weights
    tests = [
            {
                "name" : "Test 1",
                "testbench": "multiplier_delayed_0_tb.v",
                "description": "Test 1",
                "points": 5
            },
            {
                "name" : "Test 2",
                "testbench": "multiplier_delayed_1_tb.v",
                "description": "Test 2",
                "points": 10
            },
            {
                "name" : "Test 3",
                "testbench": "multiplier_multiple_runs_tb.v",
                "description": "Test 3",
                "points": 10
            },
            {
                "name" : "Test 4",
                "testbench": "multiplier_interrupt_tb.v",
                "description": "Test 4",
                "points": 10
            },
            {
                "name" : "Test 5",
                "testbench": "multiplier_held_start_tb.v",
                "description": "Test 5",
                "points": 10
            },
            {
                "name" : "Test 6",
                "testbench": "multiplier_no_start_tb.v",
                "description": "Test 6",
                "points": 15
            }
        ]

    total_score = 0
    total_max_points = sum(test['points'] for test in tests)
    test_results = []
    gradable = True
    for t in tests:
        # Go through each testset
        out = {}
        out['name'] = t['name']
        out['max_points'] = t['points']
        student_compile_command = [
            'iverilog',
            '-s', 'multiplier_test',
            '-o', executable_name
        ] + additional_files + [t['testbench'], student_file]
        compile_process = run_process(student_compile_command, 8)
        if compile_process['returncode'] != 0 or compile_process['timed_out']:
            out['points'] = 0
            out['message'] = "Status: " + 'Compilation Failed' + '\n\n' + compile_process['stderr']
            gradable = False
            test_results = [out]
            break

        structure_error = check_elaborated_components(executable_name)
        if structure_error:
            if os.path.exists(executable_name):
                os.remove(executable_name)
            out['points'] = 0
            out['message'] = "Status: Invalid Circuit\n\n" + structure_error
            gradable = False
            test_results = [out]
            break

        student_process = run_process(['./' + executable_name], 8)
        if os.path.exists(executable_name):
            os.remove(executable_name)

        if student_process['returncode'] != 0 or student_process['timed_out']:
            out['points'] = 0
            if student_process['timed_out']:
                status = 'Simulation Timed Out'
            else:
                status = 'Simulation Failed'
            out['message'] = "Test Description: " + t['description'] + '\n\n' + "Status: " + status + '\n\n' + student_process['stderr']
            test_results.append(out)
            break

        # Compile golden file
        solution_compile_command = [
            'iverilog',
            '-s', 'multiplier_test',
            '-o', executable_name
        ] + additional_files + [t['testbench'], solution_file]
        compile_process = run_process(solution_compile_command, 8)
        if compile_process['returncode'] != 0 or compile_process['timed_out']:
            print_grader_error('Reference solution failed to compile.\n\n' + compile_process['stderr'])
            return

        solution_process = run_process(['./' + executable_name], 8)
        if os.path.exists(executable_name):
            os.remove(executable_name)

        if solution_process['returncode'] != 0 or solution_process['timed_out']:
            print_grader_error('Reference solution failed to run.\n\n' + solution_process['stderr'])
            return

        # Compare
        expected_lines = normalize_trace(solution_process['stdout'])
        student_output_lines = normalize_trace(student_process['stdout'])
        failed = student_output_lines != expected_lines

        if failed:
            out['points'] = 0
            out['message'] = "Test Description: " + t['description'] + '\n\n' + "Status: " + 'Test Failed' + '\n\n' + 'Please see the Friendly advice section for hints about things you should test locally.'
            test_results.append(out)
        else:
            out['points'] = t['points']
            total_score += t['points']
            out['message'] = "Test Description: " + t['description'] + '\n\n' + "Status: " + 'Test Passed'
            test_results.append(out)

    output = {}
    output["tests"] = test_results
    output["gradable"] = gradable
    output["score"] = total_score / total_max_points

    print(dumps(output))

if __name__ == "__main__":
    main()
