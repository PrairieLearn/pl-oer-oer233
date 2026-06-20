import random
import string
import math
import json

OPTIONS = ["lw", "sw", "lbu", "lb", "sb"]

def generate(data):
    len_reg = 8

    #initialize register file
    reghex = ["0x00000000","0x10010000","0x10010004","","","","",""]

    memhex = ["","","","","","","",""]

    # reg 3-7 are random
    for ii in range(3, 8):
        temp_reg = random.randint(0x00000000, 0x4fffffff)
        reghex[ii] = "{0:#0{1}x}".format(temp_reg, 10)

    #initialize memory with random data
    for ii in range(0, 8):
        temp_mem = random.randint(0x00, 0xff)
        memhex[ii] = "{0:#0{1}x}".format(temp_mem, 4)

    data["params"]["register-file"] = "[" + ",".join(reghex) + "]"
    data["params"]["data-memory"]  = "[" + ",".join(memhex) + "]"


    op = OPTIONS[random.randint(0, len(OPTIONS)-1)]

    rs = random.randint(1,2)
    rt = random.randint(0,7)
    if op == "lw" or op == "sw":
        if rs == 1:
            imm = random.randint(0,1) * 4
            addr = imm
        else:
            imm = 0
            addr = 4
        if op == "lw":
            reghex[rt] = f"0x{memhex[addr+3][2:]}{memhex[addr+2][2:]}{memhex[addr+1][2:]}{memhex[addr][2:]}"
        if op == "sw":
            memhex[addr] = f"0x{reghex[rt][8:]}"
            memhex[addr+1] = f"0x{reghex[rt][6:8]}"
            memhex[addr+2] = f"0x{reghex[rt][4:6]}"
            memhex[addr+3] = f"0x{reghex[rt][2:4]}"
    else:
        if rs == 1:
            imm = random.randint(0,7)
            addr = imm
        else:
            imm = random.randint(-4,3)
            addr = 4 + imm
        if op == "lbu":
            reghex[rt] = f"0x000000{memhex[addr][2:]}"
        if op == "lb":
            if int(memhex[addr][2], 16) < 8:
                reghex[rt] = f"0x000000{memhex[addr][2:]}"
            else:
                reghex[rt] = f"0xffffff{memhex[addr][2:]}"
        if op == "sb":
            memhex[addr] = f"0x{reghex[rt][8:]}"

    reghex[0] = "0x00000000"

    data["params"]["inst"] = f"{op} ${rt}, {imm}(${rs})"
    data["correct_answers"]["register-file"] = reghex
    data["correct_answers"]["data-memory"]  = memhex
    
    return data
