import json
from re import search
from random import randint, shuffle, choice

def generate(data):
    ops = choice([[">>","<<","&"], [">>","<<","|"]])
    shifts = [1,2,3,5,6,7,9,10,11,13,14,15]
    masks = ["0xffffff00", "0x000000ff", "0xff000000", "0x00ffffff", "0x0000ffff"]
    
    shuffle(ops)
    shuffle(shifts)
    shuffle(masks)
    
    op1 = ops.pop(0)
    if op1 in [">>", "<<"]:
        op1 += f" {shifts.pop(0)}"
    else:
        op1 += f" {masks.pop(0)}"
    
    op2 = ops.pop(0)
    if op2 in [">>", "<<"]:
        op2 += f" {shifts.pop(0)}"
    else:
        op2 += f" {masks.pop(0)}"
    exp = f"(x {op1}) {op2}"
    
    MAX_UINT32 = 4294967295 # 0xffffffff
    x = randint(0, int(MAX_UINT32/2))
    
    # Can't use eval(exp) otherwise numbers are not truncated property in
    # intermediate operations
    part_eval = eval(f"{x} {op1}") & MAX_UINT32
    ans = eval(f"{part_eval} {op2}") & MAX_UINT32
    hex_ans = hex(ans)
    data["params"]["x"] = '0x{0:08X}'.format(x)
    data["params"]["exp"] = exp
    data["correct_answers"]["answerActual"] = hex_ans

def grade(data):
    if data["score"] == 0:
        num = search("(?<=^0x)[\da-fA-F]+$",data["submitted_answers"]["answerActual"])
        if num:
            submitted_hex_val = int(num.group(), 16)
            actual_hex_val = int(data["correct_answers"]["answerActual"], 16)
            if submitted_hex_val == actual_hex_val:
                data["partial_scores"]["answerActual"] = {"score": 1}
                data["score"] = 1