import random 
import string
import math
from random import choice

def generate(data): 
  wdata = random.randint(0,15)
  data["params"]["wdata3"] = (wdata & 8) >> 3
  data["params"]["wdata2"] = (wdata & 4) >> 2
  data["params"]["wdata1"] = (wdata & 2) >> 1
  data["params"]["wdata0"] = (wdata & 1)

  reset = random.randint(0,9)
  if reset == 0:
    data["params"]["reset"] = 1
  else:
    data["params"]["reset"] = 0

  waddr = random.randint(0,1)
  data["params"]["waddr"] = waddr

  w_en = random.randint(0,5)
  if w_en == 0:
    data["params"]["w_en"] = 0
  else:
    data["params"]["w_en"] = 1

  raddrA = random.randint(0,1)
  raddrB = 1 - raddrA
  data["params"]["raddrA"] = raddrA
  data["params"]["raddrB"] = raddrB

  reg0 = random.randint(0,15)
  data["params"]["reg0"] = hex(reg0)
  reg1 = random.randint(0,15)
  data["params"]["reg1"] = hex(reg1)

  if reset == 0:
    reg0 = 0
    reg1 = 0
  elif w_en != 0 and waddr == 0:
    reg0 = wdata
  elif w_en != 0 and waddr == 1:
    reg1 = wdata

  if raddrA == 0:
    dataA = reg0
  else:
    dataA = reg1
  if raddrB == 0:
    dataB = reg0
  else:
    dataB = reg1

  data["correct_answers"]["dataA3"] = str((dataA & 8) >> 3)
  data["correct_answers"]["dataA2"] = str((dataA & 4) >> 2)
  data["correct_answers"]["dataA1"] = str((dataA & 2) >> 1)
  data["correct_answers"]["dataA0"] = str((dataA & 1))

  data["correct_answers"]["dataB3"] = str((dataB & 8) >> 3)
  data["correct_answers"]["dataB2"] = str((dataB & 4) >> 2)
  data["correct_answers"]["dataB1"] = str((dataB & 2) >> 1)
  data["correct_answers"]["dataB0"] = str((dataB & 1))


  return data 
