import random
import re, os

def append_test(test_results, name, weight, score, output):
    results = {}
    results['name'] = name
    results['max_points'] = weight
    results['points'] = score
    results['output'] = output  #.decode('utf-8')
    # print(results)

def generate(data):

    ### Commented out until confident new grader works properly
    '''
    tests = ['no_hazards_or_flushing', 'forwarding', 'flushing', 'stalling', 'pipeline_test']

    correct_answers = {
        'no_hazards_or_flushing': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '2',
            '8': '1279',
            '9': '100',
            '10': '1',
            '11': '1279',
            '12': '0',
            '13': '236',
            '14': '1',
            '268500992': '1279',
            '268500996': '255',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'forwarding': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '101',
            '8': '1125',
            '9': '455',
            '10': '456',
            '11': '256',
            '12': '256',
            '13': '0',
            '268500992': '1',
            '268500996': '256',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'flushing': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '2',
            '8': '1279',
            '9': '100',
            '10': '0',
            '11': '236',
            '12': '1',
            '13': '1',
            '14': '100',
            '15': '1279',
            '268500992': '1',
            '268500996': '1',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'stalling': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '256',
            '5': '1024',
            '6': '1279',
            '7': '100',
            '8': '1025',
            '9': '200',
            '10': '1',
            '268500992': '1',
            '268500996': '255',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
        'pipeline_test': {
            '0': '0',
            '1': '268500992',
            '2': '1',
            '3': '255',
            '4': '1024',
            '5': '100',
            '6': '200',
            '7': '200',
            '8': '200',
            '9': '769',
            '10': '300',
            '11': '44',
            '12': '1',
            '13': '0',
            '14': '1068',
            '15': '44',
            '16': '0',
            '17': '201',
            '268500992': '44',
            '268500996': '200',
            '268501000': '1024',
            '268501004': '100',
            '268501008': '200',
        },
    }


    student_outputs = [{'test': 'no_hazards_or_flushing', 'lines': ['reg=          0\t value=         0', 'reg=          1\t value= 268500992', 'reg=          2\t value=         1', 'reg=          3\t value=       255', 'reg=          4\t value=      1024', 'reg=          5\t value=       100', 'reg=          6\t value=       200', 'reg=          7\t value=         2', 'reg=          8\t value=      1279', 'reg=          9\t value=       100', 'reg=         10\t value=         1', 'reg=         11\t value=      1279', 'reg=         12\t value=         0', 'reg=         13\t value=       236', 'reg=         14\t value=         1', 'reg=         15\t value= 268500992', 'reg=         16\t value= 268500992', 'reg=         17\t value= 268500992', 'reg=         18\t value= 268500992', 'reg=         19\t value= 268500992', 'reg=         20\t value= 268500992', 'reg=         21\t value= 268500992', 'reg=         22\t value= 268500992', 'reg=         23\t value= 268500992', 'reg=         24\t value= 268500992', 'reg=         25\t value= 268500992', 'reg=         26\t value= 268500992', 'reg=         27\t value= 268500992', 'reg=         28\t value= 268500992', 'reg=         29\t value= 268500992', 'reg=         30\t value= 268500992', 'reg=         31\t value= 268500992', 'mem= 268500992\t value=      1279', 'mem= 268500996\t value=       255', 'mem= 268501000\t value=      1024', 'mem= 268501004\t value=       100', 'mem= 268501008\t value=       200', '']}, {'test': 'forwarding', 'lines': ['reg=          0\t value=         0', 'reg=          1\t value= 268500992', 'reg=          2\t value=         1', 'reg=          3\t value=       255', 'reg=          4\t value=      1024', 'reg=          5\t value=       100', 'reg=          6\t value=       200', 'reg=          7\t value=       101', 'reg=          8\t value=      1125', 'reg=          9\t value=       455', 'reg=         10\t value=       456', 'reg=         11\t value=       256', 'reg=         12\t value=       256', 'reg=         13\t value=         0', 'reg=         14\t value= 268500992', 'reg=         15\t value= 268500992', 'reg=         16\t value= 268500992', 'reg=         17\t value= 268500992', 'reg=         18\t value= 268500992', 'reg=         19\t value= 268500992', 'reg=         20\t value= 268500992', 'reg=         21\t value= 268500992', 'reg=         22\t value= 268500992', 'reg=         23\t value= 268500992', 'reg=         24\t value= 268500992', 'reg=         25\t value= 268500992', 'reg=         26\t value= 268500992', 'reg=         27\t value= 268500992', 'reg=         28\t value= 268500992', 'reg=         29\t value= 268500992', 'reg=         30\t value= 268500992', 'reg=         31\t value= 268500992', 'mem= 268500992\t value=         1', 'mem= 268500996\t value=       256', 'mem= 268501000\t value=      1024', 'mem= 268501004\t value=       100', 'mem= 268501008\t value=       200', '']}, {'test': 'flushing', 'lines': ['reg=          0\t value=         0', 'reg=          1\t value= 268500992', 'reg=          2\t value=         1', 'reg=          3\t value=       255', 'reg=          4\t value=      1024', 'reg=          5\t value=       100', 'reg=          6\t value=       200', 'reg=          7\t value=         2', 'reg=          8\t value=      1279', 'reg=          9\t value=       100', 'reg=         10\t value=         0', 'reg=         11\t value=       236', 'reg=         12\t value=         1', 'reg=         13\t value=         1', 'reg=         14\t value=       100', 'reg=         15\t value=      1279', 'reg=         16\t value= 268500992', 'reg=         17\t value= 268500992', 'reg=         18\t value= 268500992', 'reg=         19\t value= 268500992', 'reg=         20\t value= 268500992', 'reg=         21\t value= 268500992', 'reg=         22\t value= 268500992', 'reg=         23\t value= 268500992', 'reg=         24\t value= 268500992', 'reg=         25\t value= 268500992', 'reg=         26\t value= 268500992', 'reg=         27\t value= 268500992', 'reg=         28\t value= 268500992', 'reg=         29\t value= 268500992', 'reg=         30\t value= 268500992', 'reg=         31\t value= 268500992', 'mem= 268500992\t value=         1', 'mem= 268500996\t value=         1', 'mem= 268501000\t value=      1024', 'mem= 268501004\t value=       100', 'mem= 268501008\t value=       200', '']}, {'test': 'stalling', 'lines': ['reg=          0\t value=         0', 'reg=          1\t value= 268500992', 'reg=          2\t value=         1', 'reg=          3\t value=       255', 'reg=          4\t value=       256', 'reg=          5\t value=      1024', 'reg=          6\t value=      1279', 'reg=          7\t value=       100', 'reg=          8\t value=      1025', 'reg=          9\t value=       200', 'reg=         10\t value=         1', 'reg=         11\t value= 268500992', 'reg=         12\t value= 268500992', 'reg=         13\t value= 268500992', 'reg=         14\t value= 268500992', 'reg=         15\t value= 268500992', 'reg=         16\t value= 268500992', 'reg=         17\t value= 268500992', 'reg=         18\t value= 268500992', 'reg=         19\t value= 268500992', 'reg=         20\t value= 268500992', 'reg=         21\t value= 268500992', 'reg=         22\t value= 268500992', 'reg=         23\t value= 268500992', 'reg=         24\t value= 268500992', 'reg=         25\t value= 268500992', 'reg=         26\t value= 268500992', 'reg=         27\t value= 268500992', 'reg=         28\t value= 268500992', 'reg=         29\t value= 268500992', 'reg=         30\t value= 268500992', 'reg=         31\t value= 268500992', 'mem= 268500992\t value=         1', 'mem= 268500996\t value=       255', 'mem= 268501000\t value=      1024', 'mem= 268501004\t value=       100', 'mem= 268501008\t value=       200', '']}, {'test': 'pipeline_test', 'lines': ['reg=          0\t value=         0', 'reg=          1\t value= 268500992', 'reg=          2\t value=         1', 'reg=          3\t value=       255', 'reg=          4\t value=      1024', 'reg=          5\t value=       100', 'reg=          6\t value=       200', 'reg=          7\t value=       200', 'reg=          8\t value=       200', 'reg=          9\t value=       769', 'reg=         10\t value=       300', 'reg=         11\t value=        44', 'reg=         12\t value=         1', 'reg=         13\t value=         0', 'reg=         14\t value=      1068', 'reg=         15\t value=        44', 'reg=         16\t value=         0', 'reg=         17\t value=       201', 'reg=         18\t value= 268500992', 'reg=         19\t value= 268500992', 'reg=         20\t value= 268500992', 'reg=         21\t value= 268500992', 'reg=         22\t value= 268500992', 'reg=         23\t value= 268500992', 'reg=         24\t value= 268500992', 'reg=         25\t value= 268500992', 'reg=         26\t value= 268500992', 'reg=         27\t value= 268500992', 'reg=         28\t value= 268500992', 'reg=         29\t value= 268500992', 'reg=         30\t value= 268500992', 'reg=         31\t value= 268500992', 'mem= 268500992\t value=        44', 'mem= 268500996\t value=       200', 'mem= 268501000\t value=      1024', 'mem= 268501004\t value=       100', 'mem= 268501008\t value=       200', '']}]

    reg_regex = re.compile(r'reg=\s*(\d+)\s+value=\s*(\d+)')
    mem_regex = re.compile(r'mem=\s*(\d+)\s+value=\s*(\d+)')

    earned_points = 0
    total_points = 0

    test_results = []
    for test in student_outputs:
        student_lines = test['lines']
        test_name = test['test']

        test_max_points = 0
        test_points = 0
        message = ''
        correct_answer = correct_answers[test_name]
        for line in student_lines:
            regex_match = reg_regex.match(line)
            if not regex_match:
                regex_match = mem_regex.match(line)
                if not regex_match:
                    continue
    
            register, student_output = regex_match.group(1), regex_match.group(2)

            if register in correct_answer:
                test_max_points += 1
                if int(register) < 33:
                    error_msg = 'Failed: ' + test_name + ' register ' + str(register)
                else:
                    error_msg = 'Failed ' + test_name + ' memory address ' + str(register)

                if correct_answer[register] == student_output:
                    test_points += 1
                else:
                    message += error_msg

        name = 'Machine test case: ' + test_name
        score = test_points
        weight = 20
        if test_points == test_max_points:
            output = 'Passed'
        else:
            output = message#'Failed one or more {} test cases'.format(test_name) # str(score) + ' ' + str(test_max_points) 
        earned_points += test_points / float(test_max_points)
        total_points += weight
        append_test(test_results, name, weight, score, output)
    '''

    return data