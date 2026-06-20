import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'sum_array'     # name of function being run
    data['params']['numTests'] = 1         # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    # First test case
    # Make sure the .data segment has matching values in main_0.s and main_evil_0.s
    TESTS = [{'array': ['1', '2', '3'], 'len': 3},
                {'array': ['5'], 'len': 0},
                {'array': ['-2', '5', '-1'], 'len': 3},
                {'array': ['0', '0', '0'], 'len': 3},
                {'array': ['7'], 'len': 1},
                {'array': ['3', '-3'], 'len': 2},
                {'array': ['0', '1', '3'], 'len': 2},
    ]

    test = random.choice(TESTS)

    test_array = test['array']
    test_len = test['len']
    data['params']['array'] = ', '.join(test_array)
    data['params']['len'] = test_len

    if test_len == 0:
        test0 = str(test['len']) + ' '    
    else:
        if test_len < len(test_array):
            test_array = test_array[0:test_len]
        space_array = ' '.join(test_array)
        test0 = str(test['len']) + ' ' + space_array + ' '
    correct.append(test0)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct

    return data
