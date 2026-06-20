import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm' # name of function being run
    data['params']['numTests'] = 6         # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    tests = [0, 3, 5, 7, -1, -3]
    for ii in range(len(tests)):
        total = 0
        jj = 0

        total += jj
        jj += 1
        while jj <= tests[ii]:
            total += jj
            jj += 1

        output = str(tests[ii]) + ' ' + str(total) + ' ' + str(jj) + ' ' 
        correct.append(output)

    solution = '''
  add   $5, $0, 0  # sum = 0
  add   $6, $0, 0  # i = 0
do:
  add   $5, $6, $5 # sum += i 
  add   $6, $6, 1  # i ++
while:
  ble   $6, $4, do # while()
    ''' 
    # correct is a list of test cases for the autograder, one test case per row
#    data['params']['solution'] = solution
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]
    data['params']['test2'] = correct[2]
    data['params']['test3'] = correct[3]
    data['params']['test4'] = correct[4]
    data['params']['test5'] = correct[5]
    data['params']['correct'] = correct

    return data
