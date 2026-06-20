import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'     # name of function being run
    data['params']['numTests'] = 1             # number of tests to run
    data['params']['evilTests'] = False        # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 100     # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                               # list of test case strings

    arguments = ['arg0', 'arg1', 'arg2', 'arg3']
    idx = random.randint(0, len(arguments)-1)       # pick a random line of code from CODE

    data['params']['c_code'] = arguments[idx]            # pass code snippet to html

    mips_code = ['$a0', '$a1', '$a2', '$a3']
    data['params']['mips_code'] = mips_code[idx]

    answers = [0, 5, 6, 1]

    correct.append(f'{answers[idx]} ')

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct

    return data