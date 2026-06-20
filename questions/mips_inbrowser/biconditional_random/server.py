import random
import os

OPTIONS = ["q01", "q02", "q03", "q04"]#, "q05", "q06", "q07", "q08", "q09", "q10"]
NUM_TESTS = 4

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm' # name of function being run
    data['params']['numTests'] = NUM_TESTS   # number of tests to run
    data['params']['evilTests'] = False     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 100  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    idx = random.randint(0, len(OPTIONS)-1)  # randomize question to display
    read_question(data, OPTIONS[idx])

    a0 = [0, 3, 5, 7]
    a1 = [4, 4, 5, 0]
    v0 = 0         # Final value to return 

    for ii in range(NUM_TESTS):
        if OPTIONS[idx] == "q01":
            if a0[ii] == 0 or a1[ii] != 5:
                a0[ii] += a1[ii]
            else:
                a0[ii] &= a1[ii]
            v0 = a0[ii] + a1[ii]

        elif OPTIONS[idx] == "q02":
            if a0[ii] != 0 or a1[ii] == 5:
                a0[ii] += a1[ii]
            else:
                a0[ii] &= a1[ii]
            v0 = a0[ii] + a1[ii]

        elif OPTIONS[idx] == "q03":
            if a0[ii] != 0 and a1[ii] == 5:
                a0[ii] += a1[ii]
            else:
                a0[ii] &= a1[ii]
            v0 = a0[ii] + a1[ii]
            
        elif OPTIONS[idx] == "q04":
            if a0[ii] == 0 and a1[ii] != 5:
                a0[ii] += a1[ii]
            else:
                a0[ii] &= a1[ii]
            v0 = a0[ii] + a1[ii]

        correct.append(str(v0) + ' ')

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
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
