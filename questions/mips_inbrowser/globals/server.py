import random
import os

C_FUNCS = [
'g_var2 = g_var1 + 7;',
'g_var1 = g_var2 + 7;',
'g_var2++;',
'g_var2 = g_var2 + 7;',
'g_var1++;'
]

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'  # name of function being run
    data['params']['numTests'] = 4          # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                            # list of test case strings

    g_var1 = [10, 16, 64, 255] 
    g_var2 = [4, 16, 32, 0]

    c_choice = random.randint(0,len(C_FUNCS) - 1)
    c_func = C_FUNCS[c_choice]

    c_code = '''
int g_var1 = 10;
int g_var2 = 4;
void mips_asm() {
   // other code
   // CONVERT THE FOLLOWING LINE OF CODE TO MIPS
   %s
   // other code
} 
''' % (c_func)

    data['params']['c_code'] = c_code

    mips_code = '''
.data
g_var1:
    .word 10
    .word 4
.text
main:
    la   $4, g_var1
'''

    data['params']['mips_code'] = mips_code


    for ii in range(len(g_var1)):
        if c_choice == 0:
            g_var2[ii] = g_var1[ii] + 7
            solution = '''
lw  $5, 0($4)
add $5, $5, 7
sw  $5, 4($4)
'''
        elif c_choice == 1:
            g_var1[ii] = g_var2[ii] + 7
            solution = '''
lw  $5, 4($4)
add $5, $5, 7
sw  $5, 0($4)
'''
        elif c_choice == 2:
            g_var2[ii] += 1
            solution = '''
lw  $5, 4($4)
add $5, $5, 1
sw  $5, 4($4)
'''
        elif c_choice == 3:
            g_var2[ii] += 7
            solution = '''
lw  $5, 4($4)
add $5, $5, 7
sw  $5, 4($4)
'''
        elif c_choice == 4:
            g_var1[ii] += 1
            solution = '''
lw  $5, 0($4)
add $5, $5, 1
sw  $5, 0($4)
'''

        out_str = str(g_var1[ii]) + ' ' + str(g_var2[ii]) + ' '
        correct.append(out_str)

    # correct is a list of test cases for the autograder, one test case per row
    # data['params']['solution'] = solution
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
