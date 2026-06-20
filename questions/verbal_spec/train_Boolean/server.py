import random 
import string
from booleanParser import eval_ast  # BooleanParser is in serverFilesCourse
from booleanParser import create_ast
from typing import Dict, Optional, List, Union

#List of variables for the problem, can define one per output variable
VARS = {"red": ['T','A','B'],
"yellow": ['T','A','B'],
"green": ['T','A','B'],
"C": ['T','A','B'],
"D": ['T','A','B'],
}
#Each variable can be true or False
TESTVALS = [False, True]
#Track number of test cases passed, assume none until they pass
CASES_PASSED = {}

def grade_exp(data, name):
    '''
    name is answer name from PrairieLearn
    '''
    try:
        sub_exp = create_ast(data["submitted_answers"][name]) # Student's submitted answer
        correct_exp = create_ast(data["correct_answers"][name]) # Desired expression
    except:
        data["format_errors"][name] = "Your Boolean expression for " + name + " is malformed"
    num_vars = len(VARS[name])

    #create new dictionary entry for CASES_PASSED
    eval_dict = {}
    CASES_PASSED[name] = 0

    #Builds dictionary to evaluate the ast and then calls eval_ast
    try:
        _call_eval_ast(eval_dict, num_vars, sub_exp, correct_exp, name)
    except:
        data["format_errors"][name] = "Your Boolean expression for " + name + " is malformed"

    #process score data
    if CASES_PASSED[name] == 2**num_vars:
        feedback = "For " + name + ", your expression is logically equivalent to the solution"
        score = 1
    else:
        feedback = "For " + name +", you got " + str(CASES_PASSED[name]) + " of " + str(2**num_vars) + " test cases correct"
        score = 0

    data["feedback"][name] = feedback

    data["partial_scores"][name]["score"] = score

    return data

def _call_eval_ast(eval_dict, num_vars, sub_exp, correct_exp, name):
    '''
    eval_dict will be constructed based on VARS and TESTVALS
    num_vars is the number of variables left to parse
    sub_exp is the ast form of the student's submitted expression
    correct_exp is the ast form of the the correct expression
    name is the answer name from PL to be evaluated
    '''
    if num_vars > 0:
        for x in TESTVALS:
            eval_dict[VARS[name][num_vars-1]] = x
            _call_eval_ast(eval_dict, num_vars-1, sub_exp, correct_exp, name)
    elif eval_ast(sub_exp, eval_dict) == eval_ast(correct_exp, eval_dict):
        CASES_PASSED[name] += 1

def create_random_exp(data, name):
    '''
    Creates a random Boolean expression and an accompanying truth table in params
    name is answer name from PL
    '''
    num_vars = len(VARS[name])
    correct_exp = ""
    while correct_exp == "":
        for x in range(2**num_vars):
            if random.randint(0,1):
                data["params"][name+str(x)] = 1
                mask = 1
                minterm = ""
                for y in range(num_vars):
                    if ((x & mask) >> y) == 1:
                        minterm =  VARS[name][num_vars - y - 1] + minterm
                    else:
                        minterm =  VARS[name][num_vars - y - 1] + "'" + minterm
                    mask = mask * 2
                if correct_exp == "":
                    correct_exp = minterm    
                else:
                    correct_exp = correct_exp + " + " + minterm
            else:
                data["params"][name+str(x)] = 0

    data["correct_answers"][name] = correct_exp

def generate(data):
  # row 0
  data["correct_answers"]["R0"] = "0"
  data["correct_answers"]["Y0"] = "0"
  data["correct_answers"]["G0"] = "1"
  data["correct_answers"]["C0"] = "0"
  data["correct_answers"]["D0"] = "0"

  # row 1
  data["correct_answers"]["R1"] = "0"
  data["correct_answers"]["Y1"] = "1"
  data["correct_answers"]["G1"] = "0"
  data["correct_answers"]["C1"] = "0"
  data["correct_answers"]["D1"] = "0"

  # row 2
  data["correct_answers"]["R2"] = "1"
  data["correct_answers"]["Y2"] = "0"
  data["correct_answers"]["G2"] = "0"
  data["correct_answers"]["C2"] = "0"
  data["correct_answers"]["D2"] = "1"

  # row 3
  data["correct_answers"]["R3"] = "1"
  data["correct_answers"]["Y3"] = "0"
  data["correct_answers"]["G3"] = "0"
  data["correct_answers"]["C3"] = "0"
  data["correct_answers"]["D3"] = "1"

  # row 4
  data["correct_answers"]["R4"] = "0"
  data["correct_answers"]["Y4"] = "0"
  data["correct_answers"]["G4"] = "1"
  data["correct_answers"]["C4"] = "1"
  data["correct_answers"]["D4"] = "0"

  # row 5
  data["correct_answers"]["R5"] = "0"
  data["correct_answers"]["Y5"] = "1"
  data["correct_answers"]["G5"] = "0"
  data["correct_answers"]["C5"] = "1"
  data["correct_answers"]["D5"] = "0"

  # row 6
  data["correct_answers"]["R6"] = "1"
  data["correct_answers"]["Y6"] = "0"
  data["correct_answers"]["G6"] = "0"
  data["correct_answers"]["C6"] = "1"
  data["correct_answers"]["D6"] = "1"

  # row 7
  data["correct_answers"]["R7"] = "1"
  data["correct_answers"]["Y7"] = "0"
  data["correct_answers"]["G7"] = "0"
  data["correct_answers"]["C7"] = "1"
  data["correct_answers"]["D7"] = "1"

  # Boolean expressions
  data["correct_answers"]["red"] = "A"
  data["correct_answers"]["yellow"] = "A'B"
  data["correct_answers"]["green"] = "A'B'"
  data["correct_answers"]["C"] = "T"
  data["correct_answers"]["D"] = "A"
  
  r_col = [data["correct_answers"][f"R{i}"] for i in range(8)]
  y_col = [data["correct_answers"][f"Y{i}"] for i in range(8)]
  g_col = [data["correct_answers"][f"G{i}"] for i in range(8)]
  c_col = [data["correct_answers"][f"C{i}"] for i in range(8)]
  d_col = [data["correct_answers"][f"D{i}"] for i in range(8)]
  
  data["correct_answers"]["out"] = (
    f"[{','.join(r_col)}], "
    f"[{','.join(y_col)}], "
    f"[{','.join(g_col)}], "
    f"[{','.join(c_col)}], "
    f"[{','.join(d_col)}]"
  )

  return data

def parse(data): #Screens to make sure that student entered a valid Boolean expression before grading
    '''Check that output has only valid characters in Boolean expression
    Valid characters for each PL function should be in VARS'''

    for key in VARS:
        if not data["submitted_answers"][key]:
            data["format_errors"][key] = "Your answer cannot be the empty string"
            return data


    for key in VARS:
        str = ''.join(VARS[key])
        allowed = set(str + "+*'() ")
        if not(set(data["submitted_answers"][key]) <= allowed):
            data["format_errors"][key] = "Your Boolean expression for " + key + "contained illegal characters"

        '''Check that output has at least one variable or constant in Boolean expression
        Parser doesn't handle constants well yet'''
        needed = set(str)
        if not(any(elem in data["submitted_answers"][key] for elem in needed)):
            data["format_errors"][key] = "Your Boolean expression for " + key + " does not contain any valid variables"

    return data

def grade(data):

    score = 0

    for key in VARS:
        grade_exp(data, key) # pass data and the name of the PL variable to the grade_exp function
        score += data["partial_scores"][key]["score"] 

    data["score"] = score/len(VARS)

    return data 