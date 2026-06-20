import random
import string
import math

"""Each element of the array is a variant
ans: the correct answer. The example has one of each possible correct answer for this question
code: the code that will be displayed to the student. Should be in Verilog. Addresses (e.g., rs, rt, rd) should be in green, everything else should be in red. Span changes the color. Only one signal should be colored. Make sure that your solution matches a single bus on the datapath.
"""

KEYS = ["PC", "nextPC", "PC_plus4", "overflow", "zero", "negative", "rs", "rt", "rd", "Rrs", "Rrt", "zext", "sext", "Rrd"]

def generate(data):

    data["correct_answers"]["PC"] = "checked"      #correct answer
    data["correct_answers"]["PC_plus4"] = "checked"
    data["correct_answers"]["nextPC"] = "checked"
    data["correct_answers"]["sext"] = "checked"
    data["correct_answers"]["rs"] = "checked"
    data["correct_answers"]["Rrs"] = "checked"
    data["correct_answers"]["negative"] = "checked"
    data["correct_answers"]["zero"] = "checked"

    return data

def grade(data):
    """
    Grade the checkboxes
    """
    num2check = 0
    correct = 0     # flag for whether student selected the correct checkbox
    incorrect = 0   # flag for whether student selected an incorrect checkbox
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
        data["feedback"]["not_enough"] = "<b>Looks like you missed some ports.</b>"
    if incorrect > 0:
        data["feedback"]["too_many"] = "<b>Looks like you included some ports that you don't need.</b>"

    # award points if and only if students checked only the correct checkbox.
    if correct == num2check and incorrect == 0:
        data["score"] = 1
    else:
        data["score"] = 0

    return data
