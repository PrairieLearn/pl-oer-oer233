import random
import string
import math

"""Each element of the array is a variant
ans: the correct answer. The example has one of each possible correct answer for this question
code: the code that will be displayed to the student. Should be in Verilog. Addresses (e.g., rs, rt, rd) should be in green, everything else should be in red. Span changes the color. Only one signal should be colored. Make sure that your solution matches a single bus on the datapath.
"""

KEYS = ["PC", "nextPC", "rs", "rt", "rd", "imm16", "Rrs", "Rrt", "zext", "sext", "Rrd"]
CONTROL_KEYS = ["neg", "rd_src", "wr_enable", "alu_src2", "alu_op", "2neg", "2rd_src", "2wr_enable", "2alu_src2", "2alu_op", "3neg"]

def generate(data):
    """
    Correct anwers for state portion of problem.
    Each signal that should be checked should be added below.
    """
    data["correct_answers"]["PC"] = "checked"      #correct answer
    data["correct_answers"]["nextPC"] = "checked"
    data["correct_answers"]["rt"] = "checked"
    data["correct_answers"]["Rrt"] = "checked"
    data["correct_answers"]["rd"] = "checked"
    data["correct_answers"]["Rrd"] = "checked"

    """
    Correct anwers for control signal portion of problem.
    """
    data["correct_answers"]["neg"] = "1"      #correct answer
    data["correct_answers"]["rd_src"] = "0"      #correct answer
    data["correct_answers"]["wr_enable"] = "1"      #correct answer
    data["correct_answers"]["alu_src2"] = "00"      #correct answer
    data["correct_answers"]["alu_op"] = "011"      #correct answer

    data["correct_answers"]["2neg"] = "1"      #correct answer
    data["correct_answers"]["2rd_src"] = "0"      #correct answer
    data["correct_answers"]["2wr_enable"] = "1"      #correct answer
    data["correct_answers"]["2alu_src2"] = "00"      #correct answer
    data["correct_answers"]["2alu_op"] = "110"      #correct answer
    data["correct_answers"]["3neg"] = "1"      #correct answer

    return data

def grade(data):
    """
    Grade the checkboxes
    """
    num2check = 0
    correct = 0     # flag for whether student selected the correct checkbox
    incorrect = 0   # flag for whether student selected an incorrect checkbox

    score = 0

    for key in KEYS:
        if key in data["submitted_answers"]:
            data["feedback"]["checked"+key] = "checked"  #hack to make submitted answer retain checkmark
        if key in data["correct_answers"]:
            num2check += 1
        if key in data["submitted_answers"] and key in data["correct_answers"]:
            correct += 1
        elif key in data["submitted_answers"] and key not in data["correct_answers"]:
            incorrect += 1

    if correct < num2check:
        data["feedback"]["not_enough"] = "<b>Looks like you missed some buses.</b>"
    if incorrect > 0:
        data["feedback"]["too_many"] = "<b>Looks like you included some buses that you don't need.</b>"

    # award points if and only if students checked only the correct checkbox.
    if correct == num2check and incorrect == 0:
        score += 0.25

    subtotal = 0
    for key in CONTROL_KEYS:
        if data["correct_answers"][key] == data["submitted_answers"][key]:
            if key == "2neg" or key == "3neg":
                subtotal += 0.5
            else:
                subtotal += 1

    subtotal = subtotal * .75 / 10

    score += subtotal

    data["score"] = score
    return data
