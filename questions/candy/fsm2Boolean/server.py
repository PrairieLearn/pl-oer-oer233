import random 
import string
#import math
from booleanParser import eval_ast # BooleanParser is in serverFilesCourse
from booleanParser import create_ast
from typing import Dict, Optional, List, Union

#List of variables for the problem, can define one per output variable
VARS = {"output": ['A','B','C','D','E'],
"nextB": ['A','B','C','D','E','d','n'],
"nextC": ['A','B','C','D','E','d','n'],
"nextD": ['A','B','C','D','E','d','n'],
"nextE": ['A','B','C','D','E','d','n']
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

def generate(data): 
    data["correct_answers"]["output"] = "D + E"
    data["correct_answers"]["nextB"] = "A*d'*n + B*d'*n' + D*d'*n + E*d'*n'"
    data["correct_answers"]["nextC"] = "A*d*n' + B*d'*n + C*d'*n' + D*d*n' + E*d'*n"
    data["correct_answers"]["nextD"] = "B*d*n' + C*d'*n + E*d*n'"
    data["correct_answers"]["nextE"] = "C*d*n'"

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
