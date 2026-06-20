from random import randint

# translated from halfadder/server.js

INPUTS = [[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]]
OUTPUTS = [[0,0],[0,1],[0,1],[1,0],[0,1],[1,0],[1,0],[1,1]]

def gen_question(adder_type):
    if adder_type == 'half':
        index = randint(0,3)
        a = INPUTS[index][1]
        b = INPUTS[index][2]
        c = 0

    else:
        index = randint(0,7)
        a = INPUTS[index][0]
        b = INPUTS[index][1]
        c = INPUTS[index][2]

    carry_bit, sum_bit = OUTPUTS[index]

    return a, b, c, carry_bit, sum_bit
