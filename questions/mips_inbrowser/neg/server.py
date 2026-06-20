import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'     # name of function being run
    data['params']['numTests'] = 2             # number of tests to run
    data['params']['evilTests'] = False        # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 100     # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                               # list of test case strings

    data['params']['datatype'] = "int"

    # Test cases. Each test case is an index
    # Make sure the .data segment has matching values in main_x.s
    # where x is the test case number starting with 0
    m = [5, -8]

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    for ii in range(2):
        test0 = str(-m[ii]) + ' '
        correct.append(test0)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct

    return data
