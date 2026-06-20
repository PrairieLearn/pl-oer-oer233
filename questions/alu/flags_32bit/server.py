import random 
import string
import math
from random import choice

def generate(data): 
  A = random.randint(0,0xffffffff)
  B = random.randint(0,0xffffffff)
  control = random.randint(0,7)
  mask = 0x80000000

  if A < 0x80000000:
    Amath = A
  else:
    Amath = -1*(((~A & 0xffffffff) + 1) & 0xffffffff)

  if B < 0x80000000:
    Bmath = B
  else:
    Bmath = -1*(((~B & 0xffffffff) + 1) & 0xffffffff)

  if control == 0:
    out = Amath + Bmath
    adder = Amath + Bmath
    Bover = B
  elif control == 1:
    out = Amath - Bmath
    adder = Amath - Bmath
    Bover = (((~B & 0xffffffff) + 1) & 0xffffffff)
  elif control == 2:
    out = Amath + Bmath
    adder = Amath + Bmath
    Bover = B
  elif control == 3:
    out = Amath - Bmath
    adder = Amath - Bmath
    Bover = (((~B & 0xffffffff) + 1) & 0xffffffff)
  elif control == 4:
    out = A & B
    adder = Amath + Bmath
    Bover = B
  elif control == 5:
    out = A | B
    adder = Amath - Bmath
    Bover = (((~B & 0xffffffff) + 1) & 0xffffffff)
  elif control == 6:
    out = ~(A | B) & 0xffffffff
    adder = Amath + Bmath
    Bover = B
  elif control == 7:
    out = ((~A & B) | (A & ~B) ) & 0xffffffff
    adder = Amath - Bmath
    Bover = (((~B & 0xffffffff) + 1) & 0xffffffff)

  if adder < 0:
    adderMath = ((~(-1*adder) & 0xffffffff) + 1) & 0xffffffff
  else:
    adderMath = adder

  data["params"]["control"] = '{0:03b}'.format(control)
  data["params"]["A"] = "{0:#0{1}x}".format(A,10)
  data["params"]["B"] = "{0:#0{1}x}".format(B,10)

  if out == 0:
    data["correct_answers"]["zero"] = '1'
  else:
    data["correct_answers"]["zero"] = '0'

  if control < 4:
    out = adderMath
    if adderMath & mask != 0:
      data["correct_answers"]["negative"] = '1'
    else:
      data["correct_answers"]["negative"] = '0'
  else:
    if (out & mask) != 0:
      data["correct_answers"]["negative"] = '1'
    else:
      data["correct_answers"]["negative"] = '0'

  '''
  #Debug print statements
  print('control = {0:03b}'.format(control))
  print("A = {0:#0{1}x}".format(A,10))
  print("B = {0:#0{1}x}".format(B,10))
  print("AUout = {0:#0{1}x}".format(adderMath,10))
  print("out = {0:#0{1}x}".format(out,10))
  '''

  if ((A & mask) == 0) and ((Bover & mask) == 0) and ((adderMath & mask) != 0):
    data["correct_answers"]["overflow"] = '1'
  elif ((A & mask) != 0) and ((Bover & mask) != 0) and ((adderMath & mask) == 0):
    data["correct_answers"]["overflow"] = '1'
  else:
    data["correct_answers"]["overflow"] = '0'

  return data 