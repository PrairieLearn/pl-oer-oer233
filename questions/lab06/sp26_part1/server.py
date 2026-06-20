import random
import os

def generate(data):
    # metadata for the autograder
    data['params']['problem'] = 'zero_board'   # name of function being run
    data['params']['numTests'] = 6          # number of tests to run
    data['params']['evilTests'] = True      # True: check for callee save (need main_evil_[].s ) False, do not check for callee save.
    data['params']['regular_weight'] = 80   # percent weighting to give non-evil tests, if evilTests is false, make this 100
    correct = []                            # list of test case strings

    # correct is a list of test cases for the autograder, one test case per row
    # Test 0: 3x4 board in 4x5 array (20 elements)
    # Function uses stride=4, so zeroes consecutive positions 0-11
    # Positions 12-19 remain unchanged with original values 13-20
    correct.append('0 0 0 0 0 0 0 0 0 0 0 0 13 14 15 16 17 18 19 20 ')
    # Test 1: 16x16 board in 17x17 array (289 elements)
    # Function uses stride=16, so zeroes consecutive positions 0-255
    # Positions 256-288 remain unchanged with original values 2-34
    correct.append('0 ' * 256 + ' '.join(str(i) for i in range(2, 35)) + ' ')
    # Test 2: 0x3 board in 1x4 array (4 elements) - edge case with 0 rows
    # With 0 rows, nothing should be zeroed, all values remain unchanged
    correct.append('1 2 3 4 ')
    # Test 3: 2x-1 board in 3x2 array (6 elements) - edge case with negative cols
    # With negative cols, nothing should be zeroed, all values remain unchanged
    correct.append('1 2 3 4 5 6 ')
    # Test 4: 6x5 board in 7x6 array (42 elements) - main functionality test
    # Function zeroes positions 0-29 (6 rows * 5 cols = 30 elements)
    # Positions 30-41 remain unchanged with original values 31-42
    correct.append('0 ' * 30 + ' '.join(str(i) for i in range(31, 43)) + ' ')
    # Test 5: 5x8 board in 6x9 array (54 elements) - main functionality test
    # Function zeroes positions 0-39 (5 rows * 8 cols = 40 elements)
    # Positions 40-53 remain unchanged with original values 41-54
    correct.append('0 ' * 40 + ' '.join(str(i) for i in range(41, 55)) + ' ')

    data['params']['correct'] = correct
    # Expected output shown to students (3x4 matrix of zeros)
    data['params']['test0'] = '0 0 0 0 \n0 0 0 0 \n0 0 0 0 '

    # with open('solution/soln.s', 'r') as f:
    #     solution = f.read()
    # data['params']['solution'] = solution

    return data
