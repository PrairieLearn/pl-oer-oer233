import random

def generate(data):

    numXOR = random.randint(2,7)        # choose between 2 and 7 XOR operators

    bit = random.randint(0,1)           # gen random bit
    count = bit                         # initialize a count of the number of 1s

    xors = str(bit)                     # initialize output string

    for ii in range(numXOR):
        bit = random.randint(0,1)       # gen random bit
        count += bit                    # initialize a count of the number of 1s

        xors += ' \oplus ' + str(bit)  # initialize output string


    # populate data with the correct answer for each op
    data['params']['xors'] = xors
    out = count % 2
    data["correct_answers"]["out"] = out
    odd_even = 'odd'
    if out == 0:
        odd_even = 'even'
    data['params']['feedback'] = f'There were {count} 1s in the Boolean expression, which is {odd_even}, so the output is {out}'

    return data
