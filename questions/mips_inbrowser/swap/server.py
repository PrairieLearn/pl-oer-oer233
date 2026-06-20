import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'swap'     # name of function being run
    data['params']['numTests'] = 2         # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 80  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    data['params']['datatype'] = "int"
    # First test case
    # Make sure the .data segment has matching values in main_0.s and main_evil_0.s
    xValue = 33
    yValue = 44

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test0 = str(yValue) + " " + str(xValue) + " "
    correct.append(test0)

    # Second test case
    # Make sure the .data segment has matching values in main_1.s and main_evil_1.s
    xValue = 1
    yValue = 2

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test1 = str(yValue) + " " + str(xValue) + " "
    correct.append(test1)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data