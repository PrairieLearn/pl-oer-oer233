import random
import os

CODE = [
    'y == 233',
    'y != 233',
    'y != 42',
    'y == 42',
    'y != x',
    'y == x'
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
    x = [0, 100, 233, 0]
    y = [5, 42, 233, 0]

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    for ii in range(len(x)):
        if idx == 0:   # Case y == 233
            if y[ii] == 233:
                x[ii] = x[ii] + 15
        elif idx == 1: # Case y != 233
            if y[ii] != 233:
                x[ii] = x[ii] + 15
        elif idx == 2: # Case y != 42
            if y[ii] != 42:
                x[ii] = x[ii] + 15
        elif idx == 3: # Case y == 42
            if y[ii] == 42:
                x[ii] = x[ii] + 15
        elif idx == 4:  # Case y != x
            if y[ii] != x[ii]:
                x[ii] = x[ii] + 15
        elif idx == 5:  # Case y == x
            if y[ii] == x[ii]:
                x[ii] = x[ii] + 15

        y[ii] = x[ii] | 49

        result = str(x[ii]) + ' ' + str(y[ii]) + ' '
        correct.append(result)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct

    return data
