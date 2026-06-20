import random
import os

NUM_TESTS = 4  # Number of .s files
OPTIONS = ["q01"]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

# Recursive function that looks for a desired element in a sorted array
# returns the index if the element is in the list, -1 otherwise
#   item - what to search for
#   a - array to search (sorted)
#   start - beginning index
#   end - ending index
def q01_recursion(item, a, start, end):
    if (start > end):
        return -1
    elif (a[start] == item):
        return start
    elif (a[end] == item):
        return end

    return q01_recursion(item, a, start + 1, end - 1)

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'   # name of function being run
    data['params']['numTests'] = NUM_TESTS   # number of tests to run
    data['params']['evilTests'] = True      # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 80   # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                             # list of test case strings

    idx = random.randint(0, len(OPTIONS)-1)  # randomize question to display
    read_question(data, OPTIONS[idx])

    a0 = [2, 2, 6, 12]
    a1 = [[0, 3, 4 , 13], [1, 2, 3, 4], [2, 4, 6, 8, 10], [1, 3, 6, 9, 12, 16, 18, 20]]

    # Desired correct string to be produced by first test case.
    # The main MIPS function should print something similar.
    for ii in range(4):
        out_str = ''

        # Search for an item
        if OPTIONS[idx] == "q01":
            out_str += str( q01_recursion(a0[ii], a1[ii], 0, len(a1[ii]) - 1) ) + ' '

        correct.append(out_str)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data
