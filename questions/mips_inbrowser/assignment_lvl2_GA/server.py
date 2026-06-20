import random
import os

CODE = [
    'm = ~p & n - m;',            #0
    'n = q & ~n + q;',
    'p = ~(n & p) | n;',
    'q = ~(p | q) ^ m; // ^ is bitwise XOR',
    'm = q * m & n * 5;      // Use mul $rt, $rs, imm or mul $rd, $rs, $rt for multiplication',
    'n = 3 * ~n - 3; // Use mul $rt, $rs, imm or mul $rd, $rs, $rt for multiplication',               #5
    'p = 4 * q + ~p; // Use mul $rt, $rs, imm or mul $rd, $rs, $rt for multiplication',       
    'q = 3 * n - ~m; // Use mul $rt, $rs, imm or mul $rd, $rs, $rt for multiplication',        
    'm = m + 4 ^ p * 2; // Use mul $rt, $rs, imm or mul $rd, $rs, $rt for multiplication\n                  // ^ is bitwise XOR',       
    'n = (n & ~p) | q;',
    'p = (n & p) ^ q + 1; // ^ is bitwise XOR',       #10 
    'q += p & q * 2; // Use mul $rt, $rs, imm or mul $rd, $rs, $rt for multiplication',        
    'm += p & n - 2;',
    'n = ~q & n - 1;',
    'p = (n | p) | ~(m & p);',
    'q = (q & ~n) & (p | ~m);',   #15
    'm = ~((n & p) | (m & n));',
    'n = ~((m | p) & (p | q));',
    'p = ~((p & m) | (q & p));',  
    'q = (q & p) ^ ~(n & p); // ^ is bitwise XOR'     #19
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
            m[ii] = ~p[ii] & n[ii] - m[ii]
        elif idx == 1:
            n[ii] = q[ii] & ~n[ii] + q[ii]
        elif idx == 2:
            p[ii] = ~(n[ii] & p[ii]) | n[ii]
        elif idx == 3:
            q[ii] = ~(p[ii] | q[ii]) ^ m[ii]
        elif idx == 4:
            m[ii] = q[ii] * m[ii] & n[ii] * 5
        elif idx == 5:
            n[ii] = 3 * ~n[ii] - 3
        elif idx == 6:
            p[ii] = 4 * q[ii] + ~p[ii]
        elif idx == 7:
            q[ii] = 3 * n[ii] - ~m[ii]
        elif idx == 8:
            m[ii] = m[ii] + 4 ^ p[ii] * 2
        elif idx == 9:
            n[ii] = (n[ii] & ~p[ii]) | q[ii]
        elif idx == 10:
            p[ii] = (n[ii] & p[ii]) ^ q[ii] + 1
        elif idx == 11:
            q[ii] += p[ii] & q[ii] * 2
        elif idx == 12:
            m[ii] += p[ii] & n[ii] - 2
        elif idx == 13:
            n[ii] = ~q[ii] & n[ii] - 1
        elif idx == 14:
            p[ii] = (n[ii] | p[ii]) | ~(m[ii] & p[ii])
        elif idx == 15:
            q[ii] = (q[ii] & ~n[ii]) & (p[ii] | ~m[ii])
        elif idx == 16:
            m[ii] = ~((n[ii] & p[ii]) | (m[ii] & n[ii]))
        elif idx == 17:
            n[ii] = ~((m[ii] | p[ii]) & (p[ii] | q[ii]))
        elif idx == 18:
            p[ii] = ~((p[ii] & m[ii]) | (q[ii] & p[ii]))
        elif idx == 19:
            q[ii] =  (q[ii] & p[ii]) ^ ~(n[ii] & p[ii])
        
        result = str(m[ii]) + ' ' + str(n[ii]) + ' ' + str(p[ii]) + ' ' + str(q[ii]) + ' '
        correct.append(result)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]
    data['params']['correct'] = correct

    return data