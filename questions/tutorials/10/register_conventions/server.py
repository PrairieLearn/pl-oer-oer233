import random 
import string
import math
from random import choice

CONVENTIONS = [
{"type": "at", "low": 1, "high": 1, "spec": "Which register should you never use because it is reserved for the assembler?"},
{"type": "ret", "low": 2, "high": 3, "spec": "Which register should you use for return values from functions?"},
{"type": "arg", "low": 4, "high": 7, "spec": "Which register should you use to pass arguments to a function?"}, 
{"type": "t", "low": 8, "high": 15, "spec": "Which register should you use as a temporary register whose value you can change without worrying about needing to restore the register at the end of a function?"},
{"type": "s", "low": 16, "high": 23, "spec": "Which register should you use as a temporary register whose value you need to restore at the end of a function?"},
{"type": "ker", "low": 26, "high": 27, "spec": "Which register should you use only if you are writing kernel or OS code?"},
{"type": "point", "low": 28, "high": 30, "spec": "Which register should be used exclusively as a pointer to the data memory?"},
{"type": "ra", "low": 31, "high": 31, "spec": "Which register should you use to remember the program counter of the instruction following a function call?"}
]

def generate(data): 

  choice = random.sample(CONVENTIONS, k=5)

  data['params']['prompt'] = choice[0]['spec']
  data['params']['reg0'] = '$' + str(random.randint(choice[0]['low'], choice[0]['high']))
  data['params']['correct0'] = 'correct="true"'

  for ii in range(1,5):
    data['params']['reg'+str(ii)] = '$' + str(random.randint(choice[ii]['low'], choice[ii]['high']))
    data['params']['correct'+str(ii)] = 'correct="false"'

  return data 
