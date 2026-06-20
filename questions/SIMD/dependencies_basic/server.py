import random 
import math 
from random import sample


def generate(data):
####################################################################################

    dependency_type = random.randint(0,2)

    dep = sample(('A', 'B', 'C', 'D', 'E', 'F'), 1)[0]
    no_dep0 = sample(('G','H','I','J','K','L'), 1)[0]
    no_dep1 = sample(('M','N','O','P'), 1)[0]
    no_dep2 = sample(('Q', 'R', 'S', 'T', 'U', 'V'), 1)[0]

    c_code_base = '''
{} = {} + {};
{} = {} + {};
'''

    if dependency_type == 0: #RAW
        c_code = c_code_base.format(dep, no_dep0, no_dep1, no_dep2, dep, no_dep1)
        data["params"]["WAR"] = "false"
        data["params"]["RAW"] = "true"
        data["params"]["WAW"] = "false"

    elif dependency_type == 1: #WAR
        c_code = c_code_base.format(no_dep0, dep, no_dep1, dep, no_dep1, no_dep2)
        data["params"]["WAR"] = "true"
        data["params"]["RAW"] = "false"
        data["params"]["WAW"] = "false"

    elif dependency_type == 2: #WAW
        c_code = c_code_base.format(dep, no_dep0, no_dep1, dep, no_dep2, no_dep1)
        data["params"]["WAR"] = "false"
        data["params"]["RAW"] = "false"
        data["params"]["WAW"] = "true"


    data["params"]["code"] = c_code

    return data
