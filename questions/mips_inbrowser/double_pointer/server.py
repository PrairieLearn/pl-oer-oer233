import random
import os

OPTIONS = ["q01", "q02", "q03", "q04"]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'double' # name of function being run
    data['params']['numTests'] = 4         # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 80  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                           # list of test case strings
    
    idx = random.randint(0, len(OPTIONS)-1)  # randomize question to display
    read_question(data, OPTIONS[idx])

    #1: Sum 2: Average 3: Greatest 4: Smallest

    # First test case
    first = [1,2,3,4,5]

    if idx == 0:
        test = "15 "
    elif idx == 1:
        test = "3 "
    elif idx == 2:
        test = "5 "
    elif idx == 3:
        test = "1 "

    correct.append(test)
    
    # Second test case
    second = [19, 47, 33]

    if idx == 0:
        test = "99 "
    elif idx == 1:
        test = "33 "
    elif idx == 2:
        test = "47 "
    elif idx == 3:
        test = "19 "
        
    correct.append(test)

    # Third test case
    third = []

    if idx == 0:
        test = "0 "
    elif idx == 1:
        test = "0 "
    elif idx == 2:
        test = "-1 "
    elif idx == 3:
        test = "-1 "
        
    correct.append(test)

    # Fourth test case
    fourth = [22, 92, 41, 39, 74, 89, 35]
    
    if idx == 0:
        test = "392 "
    elif idx == 1:
        test = "56 "
    elif idx == 2:
        test = "92 "
    elif idx == 3:
        test = "22 "
        
    correct.append(test)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
