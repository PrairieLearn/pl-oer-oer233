import random
import os

OPTIONS = ["q01", "q02", "q03", "q04", "q05",
           "q06", "q07", "q08", "q09", "q10",
           "q11", "q12", "q13", "q14", "q15"]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

# Yes, this is repetitive code, but it simulates recursion to ensure correct behavior
# a - array to process
# length - length of the array
def q01_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = 0
        a[length - 2] = 1
        return q01_recursion(a, length - 2)

def q02_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = 33
        a[length - 2] = 2
        return q02_recursion(a, length - 2)

def q03_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = length + 4
        a[length - 2] = length - 1
        return q03_recursion(a, length - 2)

def q04_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = length * 16
        a[length - 2] = length * 8
        return q04_recursion(a, length - 2)

def q05_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = a[length - 1] + 332
        a[length - 2] = a[length - 2] + 233
        return q05_recursion(a, length - 2)

def q06_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = a[length - 1] - 332
        a[length - 2] = a[length - 2] - 233
        return q06_recursion(a, length - 2)

def q07_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = 374 - a[length - 1]
        a[length - 2] = 233 - a[length - 2]
        return q07_recursion(a, length - 2)

def q08_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = 7 * a[length - 1] - 6
        a[length - 2] = 3 * a[length - 2] - 4
        return q08_recursion(a, length - 2)

def q09_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = 4 * a[length - 1] - 3
        a[length - 2] = 16 * a[length - 2] - 7
        return q09_recursion(a, length - 2)

def q10_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = 2 + a[length - 1]
        a[length - 2] = 33 + a[length - 2]
        return q10_recursion(a, length - 2)

def q11_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = length + a[length - 1]
        a[length - 2] = length - a[length - 2]
        return q11_recursion(a, length - 2)

def q12_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = (length + 22) * a[length - 1]
        a[length - 2] = (length + 5) * a[length - 2]
        return q12_recursion(a, length - 2)

def q13_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = (length * 8) * a[length - 1]
        a[length - 2] = (length * 4) * a[length - 2]
        return q13_recursion(a, length - 2)

def q14_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = (12 + length * 15) + a[length - 1]
        a[length - 2] = (14 + length * 7) + a[length - 2]
        return q14_recursion(a, length - 2)

def q15_recursion(a, length):
    if length - 2 >= 0:
        a[length - 1] = a[length - 1] - (length * 8)
        a[length - 2] = a[length - 2] - (length * 4)
        return q15_recursion(a, length - 2)

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'mips_asm'  # name of function being run
    data['params']['numTests'] = 4          # number of tests to run
    data['params']['evilTests'] = True     # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 80  # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                            # list of test case strings

    idx = random.randint(0, len(OPTIONS)-1) # pick a random question from OPTIONS
    read_question(data, OPTIONS[idx])

    arrays = [[0, 13, 3, -4], [1, 2, 3, 4, 5, 6, 7, 8, 9], [], [0, 0, 0, 0]]
    lengths = [4, 9, 0, 4]

    # Desired correct string to be produced by first test case
    # The main MIPS function should print something similar
    for ii in range(4):
        out_str = ''

        if OPTIONS[idx] == "q01":
            q01_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q02":
            q02_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q03":
            q03_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q04":
            q04_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q05":
            q05_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q06":
            q06_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q07":
            q07_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q08":
            q08_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q09":
            q09_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q10":
            q10_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q11":
            q11_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q12":
            q12_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q13":
            q13_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q14":
            q14_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

        elif OPTIONS[idx] == "q15":
            q15_recursion(arrays[ii], lengths[ii])
            for jj in range(lengths[ii]):
                out_str += str(arrays[ii][jj]) + ' '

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
