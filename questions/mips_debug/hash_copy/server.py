import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'hash_copy'     # name of function being run
    data['params']['numTests'] = 2         # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 80  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    # First test case
    # Make sure the .data segment has matching values in main_0.s and main_evil_0.s
    array0 = [1, 2, 25]
    hashed0 = [0, 1, 2, 0, 0, 0, 25, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test0 = " ".join(str(n) for n in hashed0) + " "
    correct.append(test0)

    # First test case
    # Make sure the .data segment has matching values in main_0.s and main_evil_0.s
    array1 = [22, 484, 135, 1150]
    hashed1 = [0, 0, 135, 22, 0, 0, 0, 0, 0, 484, 1150, 0, 0, 0, 0, 0, 0, 0, 0]

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    test1 = " ".join(str(n) for n in hashed1) + " "
    correct.append(test1)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    #data['params']['test1'] = correct[1]

    return data
