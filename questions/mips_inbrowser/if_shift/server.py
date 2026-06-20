import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm' # name of function being run
    data['params']['numTests'] = 4         # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    tests = [0, 3, 5, 7]
    for ii in range(len(tests)):
        if tests[ii] != 0:
          tests[ii] = tests[ii] << 5
        tests[ii] = tests[ii] | 1

        output = str(tests[ii]) + ' '
        correct.append(output)

    solution = '''
  beq  $a0, $0, done
  sll  $a0, $a0, 5
done:
  ori  $a0, $a0, 1
    ''' 
    # correct is a list of test cases for the autograder, one test case per row
#    data['params']['solution'] = solution
    data['params']['correct'] = correct

    return data
