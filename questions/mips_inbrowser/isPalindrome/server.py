import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'isPalindrome'     # name of function being run
    data['params']['numTests'] = 4         # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 80  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    # First test case
    # Make sure the .data segment has matching values in main_0.s and main_evil_0.s
    array0 = [67, 83, 50, 51, 51]
    pal0 = 0
    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test0 = str(pal0) + " "
    correct.append(test0)

    # Second test case
    # Make sure the .data segment has matching values in main_1.s and main_evil_1.s
    array1 = []
    pal1 = 1
    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test1 = str(pal1) + " "
    correct.append(test1)

    # Third test case
    # Make sure the .data segment has matching values in main_1.s and main_evil_1.s
    array2 = [44, 23, 55, 23, 44]
    pal2 = 1
    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test2 = str(pal2) + " "
    correct.append(test2)

    # Fourth test case
    # Make sure the .data segment has matching values in main_1.s and main_evil_1.s
    array3 = [44, 23, 66, 66, 23, 44]
    pal3 = 1
    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test3 = str(pal3) + " "
    correct.append(test3)


    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
