import random
import string
import math

"""Each element of the array is a variant
ans: the correct answer. The example has one of each possible correct answer for this question
code: the code that will be displayed to the student. Should be in Verilog. Addresses (e.g., rs, rt, rd) should be in green, everything else should be in red. Span changes the color. Only one signal should be colored. Make sure that your solution matches a single bus on the datapath.
"""
CODE = [
{"ans": "rd",       "code": '''R[<span style="color:#00aa00;">rt</span>] = {24'b0, M[R[rs]+SignExtImm](7:0)}'''},
{"ans": "Rrd",      "code": '''<span style="color:#ff0000;">R[rt]</span> = {24'b0, M[R[rs]+SignExtImm](7:0)}'''},
{"ans": "rs",       "code": '''R[rt] = {24'b0, M[R[<span style="color:#00aa00;">rs</span>]+SignExtImm](7:0)}'''},
{"ans": "Rrs",      "code": '''R[rt] = {24'b0, M[<span style="color:#ff0000;">R[rs]</span>+SignExtImm](7:0)}'''},
{"ans": "maddress", "code": '''R[rt] = {24'b0, M[<span style="color:#00aa00;">R[rs]+SignExtImm</span>](7:0)}'''},
{"ans": "lbdata",   "code": '''R[rt] = <span style="color:#ff0000;">{24'b0, M[R[rs]+SignExtImm](7:0)}</span>'''},
{"ans": "rd",       "code": '''R[<span style="color:#00aa00;">rt</span>] = M[R[rs]+SignExtImm]'''},
{"ans": "Rrd",      "code": '''<span style="color:#ff0000;">R[rt]</span> = M[R[rs]+SignExtImm]'''},
{"ans": "rs",       "code": '''R[rt] = M[R[<span style="color:#00aa00;">rs</span>]+SignExtImm]'''},
{"ans": "Rrs",      "code": '''R[rt] = M[<span style="color:#ff0000;">R[rs]</span>+SignExtImm]'''},
{"ans": "maddress", "code": '''R[rt] = M[<span style="color:#00aa00;">R[rs]+SignExtImm</span>]'''},
{"ans": "lwdata",   "code": '''R[rt] = <span style="color:#ff0000;">M[R[rs]+SignExtImm]</span>'''},
{"ans": "rt",       "code": '''M[R[rs]+SignExtImm] = R[<span style="color:#00aa00;">rt</span>]'''},
{"ans": "Rrt",      "code": '''M[R[rs]+SignExtImm] = <span style="color:#ff0000;">R[rt]</span>'''},
{"ans": "rs",       "code": '''M[R[<span style="color:#00aa00;">rs</span>]+SignExtImm] = R[rt]'''},
{"ans": "Rrs",      "code": '''M[<span style="color:#ff0000;">R[rs]</span>+SignExtImm] = R[rt]'''},
{"ans": "maddress", "code": '''M[<span style="color:#00aa00;">R[rs]+SignExtImm</span>] = R[rt]'''},
{"ans": "Rrt",    "code": '''<span style="color:#ff0000;">M[R[rs]+SignExtImm]</span> = R[rt]'''},
{"ans": "rt",       "code": '''M[R[rs]+SignExtImm](7:0) = R[<span style="color:#00aa00;">rt</span>](7:0)'''},
{"ans": "Rrt",      "code": '''M[R[rs]+SignExtImm](7:0) = <span style="color:#ff0000;">R[rt](7:0)</span>'''},
{"ans": "rs",       "code": '''M[R[<span style="color:#00aa00;">rs</span>]+SignExtImm](7:0) = R[rt](7:0)'''},
{"ans": "Rrs",      "code": '''M[<span style="color:#ff0000;">R[rs]</span>+SignExtImm](7:0) = R[rt](7:0)'''},
{"ans": "maddress", "code": '''M[<span style="color:#00aa00;">R[rs]+SignExtImm</span>](7:0) = R[rt](7:0)'''},
{"ans": "Rrt",    "code": '''<span style="color:#ff0000;">M[R[rs]+SignExtImm](7:0)</span> = R[rt](7:0)'''},
]

KEYS = ["PC", "nextPC", "branch", "jaddress", "rs", "rt", "rd", "Rrs", "Rrt", "zext", "sext", "Rrd", "maddress", "wdata", "lwdata", "lbdata"]

def generate(data):
    # choose one answer from CODE
    idx = random.randint(0,len(CODE)-1)
    data["params"]["code"] = CODE[idx]["code"]
    key = CODE[idx]["ans"]
    if key == 'PC+4':
        data["params"]["nextLeft"] = '250'
        data["params"]["nextRight"] = '70'
        key = 'nextPC'
    else:
        data["params"]["nextLeft"] = '72'
        data["params"]["nextRight"] = '35'

    data["correct_answers"]["ans"] = key      #correct answer
    data["correct_answers"][key] = "checked"  #hack to make the answer panel display check marks

    return data

def grade(data):
    correct = 0     # flag for whether student selected the correct checkbox
    incorrect = 0   # flag for whether student selected an incorrect checkbox
    for key in KEYS:
        if key in data["submitted_answers"]:
            data["feedback"]["checked"+key] = "checked"  #hack to make submitted answer retain checkmark
        if key in data["submitted_answers"] and data["correct_answers"]["ans"] == key:
            correct = 1
        elif key in data["submitted_answers"] and data["correct_answers"]["ans"] != key:
            incorrect = 1

    # award points if and only if students checked only the correct checkbox.
    if correct == 1 and incorrect == 0:
        data["score"] = 1
    else:
        data["score"] = 0

    return data
