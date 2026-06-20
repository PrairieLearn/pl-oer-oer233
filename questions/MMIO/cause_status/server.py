import random
import string
import math
import numpy as np
def generate(data):
  flag = 0
  mask = [0,0,0,0,0,0,0,0]
  pending = [0,0,0,0,0,0,0,0]
  for i in range(4):
    mask[i] = random.randint(0, 1)
    pending[i] = random.randint(0, 1)
    if (mask[i] == 1) and (pending[i] == 1):
      flag = 1


  enable = 1 if (random.random() < .7) else 0    # 80% chance that global interrupt enable is on.

  exception = [0,0,0,0,0]

  exceptbool = random.randint(0, 2)
  if exceptbool == 1:
    exception[4] = 0
    exception[3] = random.randint(0,1)
    exception[2] = 1
    exception[1] = random.randint(0,1)
    exception[0] = random.randint(0,1)


  if exceptbool == 1:
    data["params"]["int"] = 'correct="false"'
    data["params"]["exc"] = 'correct="true"'
    data["params"]["neither"] = 'correct="false"'
    #feedback = "Handle an Exception"
  elif enable == 0:
    data["params"]["int"] = 'correct="false"'
    data["params"]["exc"] = 'correct="false"'
    data["params"]["neither"] = 'correct="true"'
    #feedback = "Neither"
  elif flag == 1:
    data["params"]["int"] = 'correct="true"'
    data["params"]["exc"] = 'correct="false"'
    data["params"]["neither"] = 'correct="false"'
    #feedback = "Handle an Interrupt"
  else:
    data["params"]["int"] = 'correct="false"'
    data["params"]["exc"] = 'correct="false"'
    data["params"]["neither"] = 'correct="true"'
    #feedback = "Neither"

  data["params"]["mask7"] = mask[7]
  data["params"]["mask6"] = mask[6]
  data["params"]["mask5"] = mask[5]
  data["params"]["mask4"] = mask[4]
  data["params"]["mask3"] = mask[3]
  data["params"]["mask2"] = mask[2]
  data["params"]["mask1"] = mask[1]
  data["params"]["mask0"] = mask[0]

  data["params"]["enable"] = enable

  data["params"]["pending7"] = pending[7]
  data["params"]["pending6"] = pending[6]
  data["params"]["pending5"] = pending[5]
  data["params"]["pending4"] = pending[4]
  data["params"]["pending3"] = pending[3]
  data["params"]["pending2"] = pending[2]
  data["params"]["pending1"] = pending[1]
  data["params"]["pending0"] = pending[0]

  data["params"]["except4"] = exception[4]
  data["params"]["except3"] = exception[3]
  data["params"]["except2"] = exception[2]
  data["params"]["except1"] = exception[1]
  data["params"]["except0"] = exception[0]


  #data["params"]["ie"] = answer

  #data["params"]["feedback"] = feedback

  return data
'''
def grade(data):
  score = 0
  ie_exist = data["submitted_answers"].get("ie", "empty")
  if ie_exist == "empty":
    score = 0
  elif data["submitted_answers"]["ie"] == data["params"]["ie"]:
    score += 1

  data["score"] = score

  return data
'''
