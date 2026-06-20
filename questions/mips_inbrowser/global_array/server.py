import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'  # name of function being run
    data['params']['numTests'] = 2          # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                            # list of test case strings

    array0 = [10, 10, 20, 40, 80, 160] 
    array1 = [-5, 7, 6, -3, 3, 8]

    solution = '''
    li   $t0, 0
    li   $t1, 0
while:
    lw   $t2, 0($a0)
    beq  $t2, $0, done_loop
    add  $t1, $t1, $t2
    add  $a0, $a0, 4
    j    while
done_loop:
    sw   $t1, 0($a0)
'''

    output = '10 10 20 40 80 160 '

    correct.append(output)

    output = '-5 7 6 -3 3 8 '

    correct.append(output)

    # correct is a list of test cases for the autograder, one test case per row
    # data['params']['solution'] = solution
    data['params']['correct'] = correct

    return data