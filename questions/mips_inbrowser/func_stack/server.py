import random
import os

NUM_TESTS = 4  # Number of .s files
OPTIONS = ["q01", "q02", "q03"]#, "q04", "q05", "q06", "q07", "q08", "q09", "q10"]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'caller_callee'   # name of function being run
    data['params']['numTests'] = NUM_TESTS   # number of tests to run
    data['params']['evilTests'] = True      # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 60   # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                             # list of test case strings

    idx = random.randint(0, len(OPTIONS)-1)  # randomize question to display
    read_question(data, OPTIONS[idx])

    x = [
        [1, 2, 3, 4],
        [5, 4, 3, 6],
        [0, 4, 8, 2],
        [0, 0, 0, 0]
        ]
        

    # Desired correct string to be produced by first test case.
    # The main MIPS function should print something similar.

    flag = False   # This flag is to handle returns within conditionals
    v0 = 0         # Final value to return 

    for ii in range(NUM_TESTS):
        if OPTIONS[idx] == "q01":
            v0 = mystery(x[ii][0]) + mystery(x[ii][1])
            solution = '''
sub  $sp, $sp, 12
sw   $ra, 0($sp)
sw   $s0, 4($sp)
sw   $s1, 8($sp)
move $s0, $a0
lw   $a0, 0($a0)
jal  mystery
move $s1, $v0
lw   $a0, 4($s0)
jal  mystery
add  $v0, $v0, $s1
lw   $ra, 0($sp)
lw   $s0, 4($sp)
lw   $s1, 8($sp)
add  $sp, $sp, 12
jr   $ra
            '''
        elif OPTIONS[idx] == "q02":
            temp = x[ii][0] + x[ii][1]
            v0 = mystery(temp) + x[ii][2]
            solution = '''
sub  $sp, $sp, 12
sw   $ra, 0($sp)
sw   $s0, 4($sp)
sw   $s1, 8($sp)
lw   $s0, 0($a0)
lw   $s1, 4($a0)
add  $s1, $s0, $s1
move $s0, $a0
move $a0, $s1
jal  mystery
lw   $s0, 8($s0)
add  $v0, $v0, $s0
lw   $ra, 0($sp)
lw   $s0, 4($sp)
lw   $s1, 8($sp)
add  $sp, $sp, 12
jr   $ra
            '''

        elif OPTIONS[idx] == "q03":
            temp = mystery(x[ii][3])
            v0 = mystery(temp + x[ii][0])
            solution = '''
sub  $sp, $sp, 8
sw   $ra, 0($sp)
sw   $s0, 4($sp)
move $s0, $a0
lw   $a0, 12($a0)
jal  mystery
lw   $s0, 0($s0)
add  $a0, $s0, $v0
jal  mystery
lw   $ra, 0($sp)
lw   $s0, 4($sp)
add  $sp, $sp, 8
jr   $ra
            '''

        elif OPTIONS[idx] == "q04":
            if a0[ii] < 0:
                a0[ii] = 1
            elif a1[ii] < 0:
                a1[ii] = 1
            v0 = (a0[ii] + a1[ii]) * 2

        elif OPTIONS[idx] == "q05":
            if a0[ii] >= a1[ii]:
                a1[ii] = 0
            elif a0[ii] == 0:  
                v0 = a1[ii]
                flag = True
            else:
                a0[ii] *= 2
            
            if not flag:
                v0 = a0[ii] + 2 * a1[ii]

        elif OPTIONS[idx] == "q06":
            if a1[ii] < 2 * a0[ii]:
                a1[ii] += 1
            elif a0[ii] == 0:  
                v0 = a1[ii]
                flag = True
            else:
                a1[ii] += 5
            
            if not flag:
                v0 = a0[ii] * a1[ii]           

        elif OPTIONS[idx] == "q07":
            if a1[ii] + 1 == a0[ii]:
                a1[ii] += 2
            elif a1[ii] < 0:
                v0 = a0[ii]
                flag = True
            else:
                a0[ii] *= 3
            
            if not flag:
                v0 = a0[ii] - a1[ii]

        elif OPTIONS[idx] == "q08":
            if a0[ii] > 5:
                a1[ii] = 5
            elif a1[ii] < 10:
                v0 = a1[ii]
                flag = True
            else:
                a1[ii] *= 2
            
            if not flag:
                v0 = a0[ii] * a0[ii] * a1[ii]

        elif OPTIONS[idx] == "q09":
            a0[ii] += a1[ii]
            if a0[ii] == a1[ii]:
                v0 = a0[ii] * a1[ii]
            elif a0[ii] > a1[ii]:
                v0 = a0[ii]
            else:
                v0 = a1[ii]

        elif OPTIONS[idx] == "q10":
            a1[ii] += a0[ii]
            if a0[ii] > a1[ii]:
                v0 = a1[ii]
            elif a0[ii] < a1[ii]:
                v0 = a0[ii]
            else:
                v0 = a0[ii] + a1[ii]

        correct.append(str(v0) + ' ')


    # correct is a list of test cases for the autograder, one test case per row
    #data['params']['solution'] = solution
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data

def mystery(var1):
    return (2 * var1) + 1

def file(data):
    correct = data['params']['correct']
    temp_string = 'Expected \n'
    temp_string += str(correct[0]) + '\n' + str(correct[1])
    #correct = data['params']['correct']
    if data['filename']=='output.txt':
        return temp_string
