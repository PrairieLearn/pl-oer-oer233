import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm' # name of function being run
    data['params']['numTests'] = 8         # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    # First test case
    test0 = "a "
    correct.append(test0)
    test1 = "a "
    correct.append(test1)
    test2 = "z "
    correct.append(test2)
    test3 = "z "
    correct.append(test3)
    test4 = "# "
    correct.append(test4)
    test5 = "} "
    correct.append(test5)
    test6 = "@ "
    correct.append(test6)
    test7 = "[ "
    correct.append(test7)

    solution = '''
  ble  $a0, 64, skip_if
  bge  $a0, 91, skip_if
  add  $a0, $a0, 32
skip_if:
    '''  
    # correct is a list of test cases for the autograder, one test case per row
    #data['params']['solution'] = solution
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]
    data['params']['test2'] = correct[2]
    data['params']['test3'] = correct[3]
    data['params']['test4'] = correct[4]
    data['params']['test5'] = correct[5]
    data['params']['test6'] = correct[6]
    data['params']['test7'] = correct[7]

    data['params']['correct'] = correct

    return data
