import random
import os

CODE = [
    'm = ~(n & p);',      #10
    'm = ~(p | q);',
    'm = q & n * 5;  // You can use the mul $rt, $rs, imm instruction to perform multiplication',
    'm = 3 * ~n;  // You can use the mul $rt, $rs, imm instruction to perform multiplication',
    'm = 4 * q + ~p;  // You can use the mul $rt, $rs, imm instruction to perform multiplication',
    'm = 3 * n - ~m;  // You can use the mul $rt, $rs, imm instruction to perform multiplication',    #15
    'm = m ^ p * 2;  // You can use the mul $rt, $rs, imm instruction to perform multiplication \n                // ^ is the bitwise XOR operator',
    'm = (n & ~p) | q;',
    'm = (n & p) ^ q;  // ^ is the bitwise XOR operator',
    'm = p & q * 2;  // You can use the mul $rt, $rs, imm instruction to perform multiplication',
    'm = 2 + p * n;  // You can use the mul $rt, $rs, imm instruction to perform multiplication',     #20
    'm = q | n + 3;',
    'm = p & n - 2;',
    'm = ~q & n - 1;',    
    'm = p * 5 | ~n;  // You can use the mul $rt, $rs, imm instruction to perform multiplication'     #24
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
            m[ii] = ~(n[ii] & p[ii])
        elif idx == 1:
            m[ii] = ~(p[ii] | q[ii])
        elif idx == 2:
            m[ii] = q[ii] & n[ii] * 5
        elif idx == 3:
            m[ii] = 3 * ~n[ii]
        elif idx == 4:
            m[ii] = 4 * q[ii] + ~p[ii]
        elif idx == 5:
            m[ii] = 3 * n[ii] - ~m[ii]
        elif idx == 6:
            m[ii] = m[ii] ^ p[ii] * 2
        elif idx == 7:
            m[ii] = (n[ii] & ~p[ii]) | q[ii]
        elif idx == 8:
            m[ii] = (n[ii] & p[ii]) ^ q[ii]
        elif idx == 9:
            m[ii] = p[ii] & q[ii] * 2
        elif idx == 10:
            m[ii] = 2 + (p[ii] * n[ii])
        elif idx == 11:
            m[ii] = q[ii] | n[ii] + 3
        elif idx == 12:
            m[ii] = p[ii] & n[ii] - 2
        elif idx == 13:
            m[ii] = ~q[ii] & n[ii] - 1
        elif idx == 14:
            m[ii] = p[ii] * 5 | ~n[ii]

        result = str(m[ii]) + ' ' + str(n[ii]) + ' ' + str(p[ii]) + ' ' + str(q[ii]) + ' '
        correct.append(result)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct

    return data