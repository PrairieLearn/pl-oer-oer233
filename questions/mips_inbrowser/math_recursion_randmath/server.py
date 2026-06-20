import random
import os

NUM_TESTS = 4  # Number of .s files
OPTIONS = ["q04", "q05"]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

# Yes, this is repetitive code, but it simulates recursion to ensure correct behavior.
# The recursive functions should return an integer based on its parameter, n.
# n - number as input

# Factorial
def q01_recursion(n):
    if (n == 0):
        return 1
    return n * q01_recursion(n - 1)

# Sum of positive integers
def q02_recursion(n):
    if (n <= 0):
        return 0
    return n + q02_recursion(n - 1)

# n'th Fibonacci number
def q03_recursion(n):
    if (n == 0 or n == 1):
        return n
    return q03_recursion(n - 1) + q03_recursion(n - 2)

# f(n) = 2 * f(n - 1) + 5
def q04_recursion(n):
    if (n == 0): # f(0) = 1
        return 1
    return 2 * q04_recursion(n - 1) + 5

# f(n) = 3 * f(n - 2) - 1
def q05_recursion(n):
    if (n == 0):   # f(0) = 1
        return 1
    elif (n == 1): # f(1) = 2
        return 2
    return 3 * q05_recursion(n - 2) - 1

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'   # name of function being run
    data['params']['numTests'] = NUM_TESTS   # number of tests to run
    data['params']['evilTests'] = True      # True: check for callee save (need main_evil_[].s ) False, do not check for callee save. 
    data['params']['regular_weight'] = 80   # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                             # list of test case strings

    idx = random.randint(0, len(OPTIONS)-1)  # randomize question to display
    read_question(data, OPTIONS[idx])

    a0 = [0, 13, 3, 4]
    #a1 = [5, 0, 3, 20]

    # Desired correct string to be produced by first test case.
    # The main MIPS function should print something similar.
    for ii in range(4):
        out_str = ''

        if OPTIONS[idx] == "q01":
            out_str += str(q01_recursion(a0[ii])) + ' '

        elif OPTIONS[idx] == "q02":
            out_str += str(q02_recursion(a0[ii])) + ' '

        elif OPTIONS[idx] == "q03":
            out_str += str(q03_recursion(a0[ii])) + ' '

        elif OPTIONS[idx] == "q04":
            out_str += str(q04_recursion(a0[ii])) + ' '

        elif OPTIONS[idx] == "q05":
            out_str += str(q05_recursion(a0[ii])) + ' '

        correct.append(out_str)

    # correct is a list of test cases for the autograder, one test case per row
    data['params']['correct'] = correct
    data['params']['test0'] = correct[0]
    data['params']['test1'] = correct[1]

    return data

def file(data):
    correct = data['params']['correct']
    temp_string = 'Expected \n'
    temp_string += str(correct[0]) + '\n' + str(correct[1])
    #correct = data['params']['correct']
    if data['filename']=='output.txt':
        return temp_string
