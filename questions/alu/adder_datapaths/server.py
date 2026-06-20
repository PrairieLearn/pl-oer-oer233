import random 
import string
import math
from random import choice

def generate(data):
  ###########################################
  #Generate random A and B values for Part A#
  ###########################################
  A = random.randint(1,15)
  B = random.randint(1,15)

  S = A + B
  if S > 15:
    over0 = "Overflow"
    over1 = "No Overflow"
  else:
    over0 = "No Overflow"
    over1 = "Overflow"

  for x in range(0,4):
    data["params"]["A"+str(x)+"_0"] = (A & (1 << x)) >> x
    data["params"]["B"+str(x)+"_0"] = (B & (1 << x)) >> x
    data["correct_answers"]["s"+str(x)+"_0"] = str((S & (1 << x)) >> x)

  data["params"]["over0_0"] = over0
  data["params"]["over1_0"] = over1

  ###############################################
  #Generate random A and B sub values for Part B#
  ###############################################
  A = random.randint(1,15)
  B = random.randint(1,15)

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

  for x in range(0,4):
    data["params"]["A"+str(x)+"_1"] = (A & (1 << x)) >> x
    data["params"]["B"+str(x)+"_1"] = (B & (1 << x)) >> x
    data["correct_answers"]["s"+str(x)+"_1"] = str((S & (1 << x)) >> x)

  data["params"]["over0_1"] = over0
  data["params"]["over1_1"] = over1

  ###########################################
  #Generate random A and B values for Part C#
  ###########################################
  A = random.randint(1,15)
  B = random.randint(1,15)

  S = A - B
  if S < 0:
    over0 = "Overflow"
    over1 = "No Overflow"
  else:
    over0 = "No Overflow"
    over1 = "Overflow"

  for x in range(0,4):
    data["params"]["A"+str(x)+"_2"] = (A & (1 << x)) >> x
    data["params"]["B"+str(x)+"_2"] = (B & (1 << x)) >> x
    data["correct_answers"]["s"+str(x)+"_2"] = str((S & (1 << x)) >> x)

  data["params"]["over0_2"] = over0
  data["params"]["over1_2"] = over1

  ###########################################
  #Generate random A and B values for Part D#
  ###########################################
  A = random.randint(1,15)
  B = random.randint(1,15)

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
    data["params"]["A"+str(x)+"_3"] = (A & (1 << x)) >> x
    data["params"]["B"+str(x)+"_3"] = (B & (1 << x)) >> x
    data["correct_answers"]["s"+str(x)+"_3"] = str((S & (1 << x)) >> x)

  data["params"]["over0_3"] = over0
  data["params"]["over1_3"] = over1

  ###########################################
  #Generate random A and B values for Part E#
  ###########################################
  for x in range(0,4):
    data["correct_answers"]["s"+str(x)+"_4"] = 0

  ###########################################
  #Generate random A and B values for Part E#
  ###########################################
  A0 = random.randint(0,1)
  B0 = random.randint(0,1)
  C0 = random.randint(0,1)
  cin0 = random.randint(0,1)
  cin1 = random.randint(0,1)
  A1 = random.randint(0,1)

  data["params"]["A0_5"] = A0
  data["params"]["B0_5"] = B0
  data["params"]["C0_5"] = C0
  data["params"]["cin0_5"] = cin0
  data["params"]["cin1_5"] = cin1
  data["params"]["A1_5"] = A1

  S = A0 + B0 + C0 + cin0 + cin1 + A1*2 

  for x in range(0,2):
    data["correct_answers"]["s"+str(x)+"_5"] = str((S & (1 << x)) >> x)

  data["correct_answers"]["cout_5"] = str((S & (1 << 2)) >> 2)

  return data 
