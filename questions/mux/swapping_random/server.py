import random 
import string
import math
from random import choice

def generate(data):
  ###########################################
  #Generate random section inputs for Part A#
  ###########################################
  m0 = random.randint(0,1)
  m1 = random.randint(0,1)
  m2 = random.randint(0,1)

  data["params"]["m0_0"] = 's[' + str(m0) + ']'
  data["params"]["m1_0"] = 's[' + str(m1) + ']'
  data["params"]["m2_0"] = 's[' + str(m2) + ']'

  s0 = random.randint(0,1)  
  s1 = random.randint(0,1)  

  data["params"]["s0"] = s0
  data["params"]["s1"] = s1

  if m0 == 0:
    if s0 == 0:
      w0_0 = "d0"
    else:
      w0_0 = "d1"
  else:
    if s1 == 0:
      w0_0 = "d0"
    else:
      w0_0 = "d1"
  data["correct_answers"]["w0_0"] = w0_0


  if m1 == 0:
    if s0 == 0:
      w1_0 = "d2"
    else:
      w1_0 = "d3"
  else:
    if s1 == 0:
      w1_0 = "d2"
    else:
      w1_0 = "d3"
  data["correct_answers"]["w1_0"] = w1_0

  if m2 == 0:
    if s0 == 0:
      out = w0_0
    else:
      out = w1_0
  else:
    if s1 == 0:
      out = w0_0
    else:
      out = w1_0
  data["correct_answers"]["out0"] = out

  for s1 in range(2):
    for s0 in range(2):
      if m0 == 0:
        if s0 == 0:
          w0_0 = "d0"
        else:
          w0_0 = "d1"
      else:
        if s1 == 0:
          w0_0 = "d0"
        else:
          w0_0 = "d1"

      if m1 == 0:
        if s0 == 0:
          w1_0 = "d2"
        else:
          w1_0 = "d3"
      else:
        if s1 == 0:
          w1_0 = "d2"
        else:
          w1_0 = "d3"

      if m2 == 0:
        if s0 == 0:
          out = w0_0
        else:
          out = w1_0
      else:
        if s1 == 0:
          out = w0_0
        else:
          out = w1_0

      data["correct_answers"]["out" + str(s1) + str(s0) + "_0"] = out

  if m0 == 0 and m1 == 0 and m2 == 1:
    data["params"]["correct1"] = "Correct"
    data["params"]["correct0"] = "Incorrect"
  else:
    data["params"]["correct1"] = "Incorrect"
    data["params"]["correct0"] = "Correct"


  return data 
