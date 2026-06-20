import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'sum_array'     # name of function being run
    data['params']['numTests'] = 3         # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 20  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    # First test case
    # Make sure the .data segment has matching values in main_0.s and main_evil_0.s
    array0 = [1, 2, 3, 4, 5]
    len0 = 5

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test0 = str(sum(array0)) + " "
    correct.append(test0)

    # Second test case
    # Make sure the .data segment has matching values in main_1.s and main_evil_1.s
    array1 = []
    len1 = 0

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test1 = str(sum(array1)) + " "
    correct.append(test1)

    # Second test case
    # Make sure the .data segment has matching values in main_1.s and main_evil_1.s
    array2 = []
    len2 = -1

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test2 = str(sum(array2)) + " "
    correct.append(test2)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]
    data['params']['test2'] = correct[2]

    return data
