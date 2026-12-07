import random
import string
import math

"""Each element of the array is a variant
ans: the correct answer. The example has one of each possible correct answer for this question
code: the code that will be displayed to the student. Should be in Verilog. Addresses (e.g., rs, rt, rd) should be in green, everything else should be in red. Span changes the color. Only one signal should be colored. Make sure that your solution matches a single bus on the datapath.
"""
CODE = [
{"ans": "rs",       "code": 'PC = R[<span style="color:#00bb00;">rs</span>]', "feedback": "<code>rs</code is being used as an address field of the register file, so check the box for <code>rs</code> going into <code>A_addr</code>."},
{"ans": "Rrs",      "code": 'PC = <span style="color:#ff0000;">R[rs]</span>', "feedback": "<code>R[rs] is dereferenced data being read from the register file, so check the <code>A_data</code> box."},
{"ans": "nextPC",   "code": '<span style="color:#00bb00;">PC</span> = R[rs]', "feedback": "<code>PC</code> is being assigned to, so check the D input of <code>PC</code>."},
{"ans": "PC",     "code": '''PC = { <span style="color:#00bb00;">PC</span>+4[31:28], address, 2'b0}''', "feedback": "<code>PC</code> is being read from, so check the Q output of the <code>PC</code> register."},
{"ans": "nextPC",   "code": '''<span style="color:#00bb00;">PC</span> = { PC+4[31:28], address, 2'b0}''', "feedback": "<code>PC</code> is being assigned to, so check the D input of <code>PC</code>."},
{"ans": "address",  "code": '''PC = { PC+4[31:28], <span style="color:#00bb00;">address</span>, 2'b0}''', "feedback": "<code>address</code> comes from the J-type instruction format, which makes it a subset of the inst[31:0] bus, so check the <code>data</code> output of the instruction memory."},
{"ans": "rd",       "code": 'R[<span style="color:#00bb00;">31</span>] = PC+4; PC = JumpAddr', "feedback": "<code>31</code> is the destination register address where we want to assign to, so check the <code>W_addr</code> input of the register file."},
{"ans": "Rrd",      "code": '<span style="color:#ff0000;">R[31]</span> = PC+4; PC = JumpAddr', "feedback": "<code>R[31]</code> means that register 31 in the register file is being assigned new data, so check the <code>W_data</code> input of the register file."},
{"ans": "PC",     "code": 'R[31] = <span style="color:#00bb00;">PC</span>+4; PC = JumpAddr', "feedback": "<code>PC</code> is being read from, so check the Q output of the <code>PC</code> register."},
{"ans": "nextPC",   "code": 'R[31] = PC+4; <span style="color:#00bb00;">PC</span> = JumpAddr', "feedback": "<code>PC</code> is being assigned to, so check the D input of <code>PC</code>."},
{"ans": "nextPC",   "code": '''<span style="color:#00bb00;">PC</span> = PC+4 + {14{immediate[15]}, immediate, 2'b0}''', "feedback": "<code>PC</code> is being assigned to, so check the D input of <code>PC</code>."},
{"ans": "PC",     "code": '''PC = <span style="color:#00bb00;">PC</span>+4 + {14{immediate[15]}, immediate, 2'b0}''', "feedback": "<code>PC</code> is being read from, so check the Q output of the <code>PC</code> register."},
{"ans": "sext",     "code": '''PC = PC+4</span> + {<span style="color:#ff0000;">14{immediate[15]}, immediate,</span> 2'b0}''', "feedback": "The Verilog is sign extending the immediate field, so check the output of the sign extender."},
]

KEYS = ["PC", "nextPC", "PC+4", "rs", "rt", "rd", "imm16", "Rrs", "Rrt", "zext", "sext", "Rrd", "address"]

def generate(data):
    # choose one answer from CODE
    idx = random.randint(0,len(CODE)-1)
    data["params"]["code"] = CODE[idx]["code"]
    key = CODE[idx]["ans"]
    data["params"]["nextLeft"] = '72'
    data["params"]["nextRight"] = '35'

    data["params"]["feedback"] = CODE[idx]["feedback"]
    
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
