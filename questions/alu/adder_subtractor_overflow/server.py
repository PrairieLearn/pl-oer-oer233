import random 
import string
import math
from random import choice

def generate(data):
  #Generate random A, B, and sub values for problem 
  A = random.randint(0,15)
  B = random.randint(0,15)
  sub = random.randint(0,1)

  if sub == 0:
    S = A + B
    if A < 8 and B < 8 and S > 7:
      over0 = "Overflow"
      over1 = "No Overflow"
    elif A > 7 and B > 7 and (S > 15 and S < 24):
      over0 = "Overflow"
      over1 = "No Overflow"
    else:
      over0 = "No Overflow"
      over1 = "Overflow"
  else:
    S = A - B
    if A < 8 and B > 7 and (S < 0 and S > -9):
      over0 = "Overflow"
      over1 = "No Overflow"
    elif A > 7 and B < 8 and (S > 0 and S < 8):
      over0 = "Overflow"
      over1 = "No Overflow"
    else:
      over0 = "No Overflow"
      over1 = "Overflow"

  for x in range(0,4):
    data["params"]["A"+str(x)] = (A & (1 << x)) >> x
    data["params"]["B"+str(x)] = (B & (1 << x)) >> x
    data["correct_answers"]["s"+str(x)] = str((S & (1 << x)) >> x)

  data["params"]["sub"] = sub
  data["params"]["over0"] = over0
  data["params"]["over1"] = over1

  return data 
