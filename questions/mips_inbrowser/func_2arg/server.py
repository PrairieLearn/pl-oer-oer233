import random
import os

NUM_TESTS = 4  # Number of .s files
OPTIONS = ["q01", "q02", "q03", "q04", "q05", "q06", "q07", "q09", "q10"]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'   # name of function being run
    data['params']['numTests'] = NUM_TESTS   # number of tests to run
    data['params']['evilTests'] = False      # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100   # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                             # list of test case strings

    idx = random.randint(0, len(OPTIONS)-1)  # randomize question to display
    read_question(data, OPTIONS[idx])

    a0 = [0, 13, 3, -4]
    a1 = [5, 0, 3, 20]

    # Desired correct string to be produced by first test case.
    # The main MIPS function should print something similar.

    for ii in range(NUM_TESTS):
        flag = False   # This flag is to handle returns within conditionals
        v0 = 0         # Final value to return 
        if OPTIONS[idx] == "q01":
#            print(str(a0[ii]) + ' ' + str(a1[ii])) 
            if a1[ii] < a0[ii]:
                a1[ii] = 0
            elif a0[ii] == 0:
                v0 = a1[ii]
                flag = True
            else:
                a0[ii] *= 2
#            print(str(a0[ii]) + ' ' + str(a1[ii])) 

            if not flag:
                v0 = a0[ii] + a1[ii]
#            print(v0) 

            solution = '''
  bge   $a1, $a0, elif
  li    $a1, 0
  j     done
elif:
  bne   $a0, $0, else
  move  $v0, $a1
  jr    $ra
else:
  mul   $a0, $a0, 2
done:
  add   $v0, $a0, $a1
  jr    $ra
            '''

        elif OPTIONS[idx] == "q02":
            if a1[ii] < a0[ii]:
                a1[ii] = 0
            elif a0[ii] == 0:
                a0[ii] = a1[ii]
            else:
                a0[ii] *= 2
            v0 = a0[ii] + a1[ii]
            solution = '''
  bge   $a1, $a0, elif
  li    $a1, 0
  j     done
elif:
  bne   $a0, $0, else
  move  $a0, $a1
  j     done
else:
  mul   $a0, $a0, 2
done:
  add   $v0, $a0, $a1
  jr    $ra
            '''

        elif OPTIONS[idx] == "q03":
            if a0[ii] < a1[ii]:
                a1[ii] = 1
            elif a0[ii] == 0:
                v0 = a1[ii]
                flag = True
            else:
                a1[ii] *= 3
            
            if not flag:
                v0 = a1[ii] - a0[ii]
            solution = '''
  bge   $a0, $a1, elif
  li    $a1, 1
  j     done
elif:
  bne   $a0, $0, else
  move  $v0, $a1
  jr    $ra
else:
  mul   $a1, $a1, 3
done:
  sub   $v0, $a1, $a0
  jr    $ra
            '''
            
        elif OPTIONS[idx] == "q04":
            if a0[ii] < 0:
                a0[ii] = 1
            elif a1[ii] < 0:
                a1[ii] = 1
            v0 = (a0[ii] + a1[ii]) * 2
            solution = '''
  bge   $a0, $0, elif
  li    $a0, 1
  j     done
elif:
  bge   $a1, $0, done
  li    $a1, 1
done:
  add   $v0, $a1, $a0
  mul   $v0, $v0, 2
  jr    $ra
            '''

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
            solution = '''
  bge   $a0, $a1, elif
  li    $a1, 1
  j     done
elif:
  bne   $a0, $0, else
  move  $v0, $a1
  jr    $ra
else:
  mul   $a1, $a1, 3
done:
  sub   $v0, $a1, $a0
  jr    $ra
            '''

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
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]
#    data['params']['solution'] = solution

    return data
