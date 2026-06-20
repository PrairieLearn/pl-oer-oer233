import random
import os

functions = {
    '*xp + *yp': lambda x, y: x + y,
    '*xp - *yp': lambda x, y: x - y,
    '*yp - *xp': lambda x, y: y - x,
    '*xp & *yp': lambda x, y: x & y,
    '*xp | *yp': lambda x, y: x | y,
    '*xp ^ *yp': lambda x, y: x ^ y,
    '2 * (*xp)': lambda x, y: 2 * x,
    '5 - *yp': lambda x, y: 5 - y,
    # '3 * (*xp) - 2 * (*yp)': lambda x, y: 3 * x - 2 * y,
    # These make sure the student is paying attention
    '*xp + *xp': lambda x, y: 2 * x,
    '*yp - *yp': lambda x, y: 0
}

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'pointer_manipulation'     # name of function being run
    data['params']['numTests'] = 4         # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 80  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings

    data['params']['datatype'] = "int"
    
    potentialQuestions = list(functions.keys())

    equationA = random.choice(potentialQuestions)
    potentialQuestions.remove(equationA)
    equationB = random.choice(potentialQuestions)

    data['params']['equationA'] = equationA
    data['params']['equationB'] = equationB

    
    # Make sure the .data segment has matching values in main_[test#].s and main_evil_[test#].s
    pointerValues = [(33, 44), (1, 2), (120, 40), (66, 39)]

    for xValue, yValue in pointerValues:
        solutionA = functions[equationA](xValue, yValue)
        solutionB = functions[equationB](xValue, yValue)

        correct.append(f'{solutionA} {solutionB} ')


    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
