import random
import string
import math

"""Each element of the array is a variant
ans: the correct answer. The example has one of each possible correct answer for this question
code: the code that will be displayed to the student. Should be in Verilog. Addresses (e.g., rs, rt, rd) should be in green, everything else should be in red. Span changes the color. Only one signal should be colored. Make sure that your solution matches a single bus on the datapath.
"""
CODE = [
{"ans": "PC",       "code": 'R[rt] = <span style="color:#ff0000;">PC</span>'},
{"ans": "nextPC",   "code": '<span style="color:#ff0000;">PC</span> = R[31]'},
{"ans": "rs",       "code": 'R[rt] = R[<span style="color:#00bb00;">rs</span>]'},
{"ans": "rs",       "code": 'R[rd] = R[<span style="color:#00bb00;">29</span>] + R[rt]'},
{"ans": "rt",       "code": 'R[rd] = -R[<span style="color:#00bb00;">rt</span>]'},
{"ans": "rt",       "code": 'R[rd] = R[rs] - R[<span style="color:#00bb00;">30</span>]'},
{"ans": "rd",       "code": 'R[<span style="color:#00bb00;">rd</span>] = R[rs] + PC'},
{"ans": "imm16",    "code": '''R[rt] = {<span style="color:#ff0000;">imm16</span>, 16'b0}'''},
{"ans": "Rrs",      "code": 'PC = <span style="color:#ff0000;">R[31]</span> + R[rt]'},
{"ans": "Rrt",      "code": 'R[rd] = R[rs] + (<span style="color:#ff0000;">R[rt]</span> << shamt)'},
{"ans": "zext",     "code": '''R[rt] = <span style="color:#ff0000;">{16'b0, imm16}</span>'''},
{"ans": "sext",     "code": '''R[rt] = ~(<span style="color:#ff0000;">{16{imm16[15]}, imm16}</span>)'''},
{"ans": "Rrd",     "code": '''<span style="color:#ff0000;">R[rt]</span> = ~R[rs]'''},
]

KEYS = ["PC", "nextPC", "rs", "rt", "rd", "imm16", "Rrs", "Rrt", "zext", "sext", "Rrd"]

def generate(data):
    # choose one answer from CODE
    idx = random.randint(0,len(CODE)-1)
    data["params"]["code"] = CODE[idx]["code"]
    key = CODE[idx]["ans"]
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
