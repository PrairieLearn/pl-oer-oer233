import random
import os

def generate(data):
    data['params']['problem'] = 'toggle_light'
    data['params']['numTests'] = 7
    data['params']['evilTests'] = True
    data['params']['regular_weight'] = 70

    correct = []
    # main_0
    correct.append('0 1 0 1 1 1 0 1 0 ')
    # main_1
    correct.append('1 1 0 1 0 0 0 0 0 ')
    # main_2 (6x5 top-edge, num_colors=3, action=2)
    correct.append('0 0 1 2 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 ')
    # main_3 (3x4 right-edge, num_colors=5, action=4)
    correct.append('0 1 2 2 4 0 0 1 3 4 0 0 ')
    # main_4 (4x4 center, num_colors=4, action=7)
    correct.append('0 1 2 3 1 2 2 0 2 2 3 0 3 0 0 2 ')

    # main_5 row=0 col=0 (single-line output)
    # header + guards + board[0..8]
    correct.append('3 3 2 287454020 1432778632 1 1 0 1 0 0 0 0 0 ')

    # main_6 should not modify ANY board bytes (single-line output)
    # line: header then sampled bytes:
    # 3 3 2 170 170 170 170 170
    correct.append('3 3 2 170 170 170 170 170 ')

    data['params']['correct'] = correct

    # UI-only Expected Output (matrix style) — optional, keep/extend as you like
    data['params']['test0'] = "0 1 0\n1 1 1\n0 1 0\n"

    return data
