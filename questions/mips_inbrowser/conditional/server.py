import random
import os

CODE = [
    'x == 0',
    'x != 0',
    'x != 5',
    'x == 5',
    'x != y',
    'x == y'
]

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'     # name of function being run
    data['params']['numTests'] = 4             # number of tests to run
    data['params']['evilTests'] = False        # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 100     # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                               # list of test case strings

    data['params']['datatype'] = "int"

    idx = random.randint(0, len(CODE)-1)       # pick a random line of code from CODE
    code = CODE[idx]

    data['params']['c_code'] = code            # pass code snippet to html

    # Test cases. Each test case is an index
    # Make sure the .data segment has matching values in main_x.s
    # where x is the test case number starting with 0
    x = [0, 145, 248, 0]
    y = [5, 0, 3, 0]

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    for ii in range(len(x)):
        if idx == 0:
            if x[ii] == 0:
                x[ii] = x[ii] + 1
        elif idx == 1:
            if x[ii] != 0:
                x[ii] = x[ii] + 1
        elif idx == 2:
            if x[ii] != 5:
                x[ii] = x[ii] + 1
        elif idx == 3:
            if x[ii] == 5:
                x[ii] = x[ii] + 1
        elif idx == 4:
            if x[ii] != y[ii]:
                x[ii] = x[ii] + 1
        elif idx == 5:
            if x[ii] == y[ii]:
                x[ii] = x[ii] + 1

        y[ii] = x[ii] & 15
        
        result = str(x[ii]) + ' ' + str(y[ii]) + ' '
        correct.append(result)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct

    return data