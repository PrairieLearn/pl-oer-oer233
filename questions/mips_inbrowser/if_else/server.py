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
        if tests[ii] == 0:
            tests[ii] = 54
        elif tests[ii] != 5:
            tests[ii] = 5
        else:
            tests[ii] = 24

        output = str(tests[ii]) + ' '
        correct.append(output)

    solution = '''
  li   $t0, 5
  bne  $a0, $0, else_if
  li   $a0, 54
  j    done
else_if:
  beq  $a0, $t0, else
  li   $a0, 5
  j    done
else:
  li   $a0, 24
done:
    ''' 
    # correct is a list of test cases for the autograder, one test case per row
#    data['params']['solution'] = solution
    data['params']['test0'] = str(tests[0])
    data['params']['test1'] = str(tests[1])
    data['params']['test2'] = str(tests[2])
    data['params']['test3'] = str(tests[3])
    data['params']['correct'] = correct

    return data
