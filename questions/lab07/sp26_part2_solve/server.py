import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'solve'             # name of function being run
    data['params']['numTests'] = 6                  # number of tests to run
    data['params']['evilTests'] = True              # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 70           # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                                    # list of test case strings

    # correct is a list of test cases for the autograder, one test case per row
    # Format: "return_value solution_array_contents"
    # test0: 1x1 board [1], num_colors=2 -> solve by toggling once
    correct.append('1 1 ')
    # test1: 2x2 board [1,1,1,0], num_colors=2 -> backtracking needed
    correct.append('1 1 0 0 0 ')
    # test2: 3x3 board [0,1,0,1,1,1,0,1,0], num_colors=2 -> row!=0 deterministic
    correct.append('1 0 0 0 0 1 0 0 0 0 ')
    # test3: 1x1 board [1], num_colors=3 -> solution needs action=2
    correct.append('1 2 ')
    # test4: 2x2 board [1,1,1,0], num_colors=3 -> multi-cell with 3 colors
    correct.append('1 0 1 1 1 ')
    # test5: 0x3 board (num_rows=0) -> edge case, returns 1
    correct.append('1 ')

    data['params']['correct'] = correct
    data['params']['test0'] = '1 0 0 0 0 1 0 0 0 0 '

    # with open('solution/soln.s', 'r') as f:
    #     solution = f.read()
    # data['params']['solution'] = solution

    return data
