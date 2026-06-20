import random 
from random import sample
import math 

def getSize(Ctype):
    if Ctype in ['double', 'long long']:
        return 64
    elif Ctype in ['int', 'float']:
        return 32
    elif Ctype in [ 'short']:
        return 16
    elif Ctype in ['char']:
        return 8

def generate(data):
####################################################################################

    Ctype = sample(('int', 'float', 'short', 'char', 'double', 'long long'), 1)[0]
    typeSize = getSize(Ctype)

    high_value = 128//typeSize

    value = random.randint(-2,high_value+1)

    data["params"]["k"] = value

    c_code_base = '''
{} a[LEN], b[LEN];
//some other stuff happens
for (int i = val ; i < (LEN2 - k) ; i ++) {{
   a[i] = a[i+k] + b[i];
}}
'''

    c_code = c_code_base.format(Ctype)
    # Fixed by CH on 4/23/2020 by switching around the vars below
    if value <= 0-high_value or value >= 0:
        data["params"]["vector"] = "true"
        data["params"]["no_vector"] = "false"
    else:
        data["params"]["vector"] = "false"
        data["params"]["no_vector"] = "true"

    # Fixed by CH on 4/23/2020 by switching around the vars below
    data["correct_answers"]["low_value"] = -high_value
    data["correct_answers"]["high_value"] = 0

    data["params"]["code"] = c_code

    return data
