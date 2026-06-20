import random 
import math 
from random import sample


def generate(data):
####################################################################################

    choices = ['4 integers', '8 shorts', '2 long long', '8 characters and 2 integers', '3 integers',  '8 doubles',  '1 double and 2 floats']
    choice = random.randint(0,len(choices)-1)

    data['params']['variables'] = choices[choice]
    if choice <= 2:
        data["params"]["yes"] = "true"
        data["params"]["no"] = "false"

    else:
        data["params"]["yes"] = "false"
        data["params"]["no"] = "true"

    return data
