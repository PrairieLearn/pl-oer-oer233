import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'gcd_recurse' # name of function being run
    data['params']['numTests'] = 4         # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 80  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    # First test case
    int0_0 = 10
    int0_1 = 15

    test0 = "5 "
    correct.append(test0)

    # Second test case
    int1_0 = 40
    int1_1 = 30

    test1 = "10 "
    correct.append(test1)

    # Third test case
    int2_0 = 6
    int2_1 = 6

    test2 = "6 "
    correct.append(test2)

    # Fourth test case
    int2_0 = 5
    int2_1 = 3

    test2 = "1 "
    correct.append(test2)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
