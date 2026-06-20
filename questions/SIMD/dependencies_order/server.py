import random 
import math 
from random import sample
import array
import numpy


def generate(data):
####################################################################################

    statements = ['A = B + D;', 'C = A + T;', 'Z = P + T;']
    choices = array.array('q',[0, 1, 2])
    random.shuffle(choices)

    data['params']['first'] = statements[choices[0]]
    data['params']['second'] = statements[choices[1]]
    data['params']['third'] = statements[choices[2]]


    if choices[0] == 0 or (choices[1] == 0 and choices[2] == 1):
        data["params"]["yes"] = "true"
        data["params"]["no"] = "false"

    else:
        data["params"]["yes"] = "false"
        data["params"]["no"] = "true"

    return data
