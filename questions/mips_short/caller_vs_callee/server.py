import random
import string
import math


def generate(data):
    
    mips = ["add $s0, $t0, $ra\njal callee_function","add $a0, $s0, $ra\njal callee_function"]
    index = random.randint(0,1)
    regs = ["$t0", "$a0"]
    data["params"]["caller"] = regs[index]
    if index == 0:
        t0_val = random.randint(0,100)
        ra_val = random.randint(2000,3000)*4
        s0_val = t0_val + ra_val
    else:
        s0_val = random.randint(0,100)
        ra_val = random.randint(2000,3000)
        t0_val = s0_val + ra_val
    data["params"]['mips'] = mips[index]
    data["params"]["t0_val"] = t0_val
    data["params"]["ra_val"] = ra_val
    data["params"]["s0_val"] = s0_val
    correct = [["NA",str(s0_val),"NA"],["NA",str(s0_val),"NA"]]
    for i in range(1,4):
        data["correct_answers"]["M" +
                                str(i) + "_mid"] = correct[index][i-1]

    return data
