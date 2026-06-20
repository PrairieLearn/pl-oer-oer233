import random
import os

CODE = [
    'm = n + p;',         #0
    'm = p + n;',
    'm = n - p;',
    'm = p - n;',
    'm = q + 5;',
    'm = n ^ q;   // ^ is the bitwise XOR operator',         #5
    'm = n | p;',
    'm = q | p;',
    'm = ~p & n;',
    'm = q & ~n;',
] 

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'     # name of function being run
    data['params']['numTests'] = 4             # number of tests to run
    data['params']['evilTests'] = False        # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 100     # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                               # list of test case strings

    data['params']['datatype'] = "int"

    idx = random.randint(0, len(CODE)-1)       # pick a random line of code from CODE
    code = CODE[idx]

    data['params']['c_code'] = code            # pass code snippet to html

    # Test cases. Each test case is an index
    # Make sure the .data segment has matching values in main_x.s
    # where x is the test case number starting with 0
    m = [0, 0, 0, 0]
    n = [5, -8, 55, 24]
    p = [6, 15, 32, -4]
    q = [1, -1, 1, -1]

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    for ii in range(len(m)):
        if idx == 0:
            m[ii] = n[ii] + p[ii]
        elif idx == 1:
            m[ii] = p[ii] + n[ii]
        elif idx == 2:
            m[ii] = n[ii] - p[ii]
        elif idx == 3:
            m[ii] = p[ii] - n[ii]
        elif idx == 4:
            m[ii] = q[ii] + 5
        elif idx == 5:
            m[ii] = n[ii] ^ q[ii]
        elif idx == 6:
            m[ii] = n[ii] | p[ii]
        elif idx == 7:
            m[ii] = q[ii] | p[ii]
        elif idx == 8:
            m[ii] = ~p[ii] & n[ii]
        elif idx == 9:
            m[ii] = q[ii] & ~n[ii]
        elif idx == 10:
            m[ii] = ~(n[ii] & p[ii])
        elif idx == 11:
            m[ii] = ~(p[ii] | q[ii])
        elif idx == 12:
            m[ii] = q[ii] & n[ii] * 5
        elif idx == 13:
            m[ii] = 3 * ~n[ii]
        elif idx == 14:
            m[ii] = 4 * q[ii] + ~p[ii]
        elif idx == 15:
            m[ii] = 3 * n[ii] - ~m[ii]
        elif idx == 16:
            m[ii] = m[ii] ^ p[ii] * 2
        elif idx == 17:
            m[ii] = (n[ii] & ~p[ii]) | q[ii]
        elif idx == 18:
            m[ii] = (n[ii] & p[ii]) ^ q[ii]
        elif idx == 19:
            m[ii] = p[ii] & q[ii] * 2
        elif idx == 20:
            m[ii] = 2 + p[ii] * n[ii]
        elif idx == 21:
            m[ii] = q[ii] | n[ii] + 3
        elif idx == 22:
            m[ii] = p[ii] & n[ii] - 2
        elif idx == 23:
            m[ii] = ~q[ii] & n[ii] - 1
        elif idx == 24:
            m[ii] = p[ii] * 5 | ~n[ii]

        result = str(m[ii]) + ' ' + str(n[ii]) + ' ' + str(p[ii]) + ' ' + str(q[ii]) + ' '
        correct.append(result)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct

    return data