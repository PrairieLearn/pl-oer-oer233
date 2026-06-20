import random
import string
import math

def generate(data):
    len_reg = 8
    ops = {
        'add': lambda x, y: x + y,
        'sub': lambda x, y: x - y,
        'and': lambda x, y: x & y,
        'or' : lambda x, y: x | y,
        'xor': lambda x, y: x ^ y,
        'nor': lambda x, y: (x ^ 0xffffffff) & (y ^ 0xffffffff)
    }
    #initialize register file
    reg_file = [0x00] * len_reg
    init_reg = reg_file.copy()
    init_reg[0] = formatHex(reg_file[0])
    for ii in range(1, len(reg_file)):
        reg_file[ii] = random.randint(0x00, 0x4f)
        init_reg[ii] = formatHex(reg_file[ii])
    data["params"]["rinit"] = init_reg
    #choose random operation and random source and destination registers
    op = list(ops.keys())[getRandom(len(ops))]

    regW = random.randint(1, len_reg-1)
    regR0 = getRandom(len_reg)
    regR1 = getRandom(len_reg)

    #format instruction to send to html
    data["params"]["inst"] = f"{op} ${regW}, ${regR0}, ${regR1}"

    #update the register file 
    opFunc = ops[op]
    reg_file[regW] = opFunc(reg_file[regR0], reg_file[regR1])
    if reg_file[regW] < 0:
        reg_file[regW] = 0xffffffff + reg_file[regW] + 0x1
    reg_file[0] = 0x00

    final_reg = reg_file.copy()
    for ii in range(len_reg):
        final_reg[ii] = formatHex(reg_file[ii])

    data["correct_answers"]["rfinal"] = final_reg
    return data

def getRandom(limit):
    return random.randint(0, limit-1)

def formatHex(hexVal):
    return "{0:#0{1}x}".format(hexVal, 10)
