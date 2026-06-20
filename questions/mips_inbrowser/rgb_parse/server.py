import random
import os


def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'  # name of function being run
    data['params']['numTests'] = 4          # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                            # list of test case strings

    red = [0, 16, 64, 255] 
    green = [64, 16, 32, 0]
    blue = [128, 0, 64, 16]
    color = [0, 0, 0, 0]

    for ii in range(len(red)):
#        color[ii] = red[ii]*256*256 + green[ii]*256 + blue[ii]
#        print(color[ii])

        out_str = str(red[ii]) + ' ' + str(green[ii]) + ' ' + str(blue[ii]) + ' '
        correct.append(out_str)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
