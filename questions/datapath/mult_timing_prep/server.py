import json
import math
import random


def generate(data):
##########################################################
##GOAL IS TO CREATE A JSON THAT LOOKS LIKE THE FOLLOWING##
##########################################################
#  { "signal" : [
#  { "name": "clk",  "wave": "lP....." },
#  { "name": "n",  "wave": "10..........", "period": 0.5},
#  { "name": "d",  "wave": "10..........", "period": 0.5}
#],
#  "config" : { "hscale" : 1.5 },
#   "head":{
#   tick:0
# }
#}

  # values to put in the wave portion of the JSON
  wire_val = ['0','1']
  bus_sym = ['=','.']

  #strings for data portion of the JSON


  randX = str(random.randint(1,9))
  randY = str(random.randint(1,9))
  randA = random.randint(0,4)
  randB = random.randint(0,15)
  if randB > 9:
    randB = 0
  randP = random.randint(0,4)
  randState = random.choice(['W','A','S','D'])

  if randState == 'W':
    sLAB = "1"
    sLP = "1"
    sSAB = "0"
    sOP = "0"
    sD = "0"
  elif randState == 'A':
    sLAB = "1"
    sLP = "1"
    sSAB = "1"
    sOP = "1"
    sD = "0"
  elif randState == 'S':
    sLAB = "1"
    sLP = "0"
    sSAB = "1"
    sOP = "x"
    sD = "0"
  elif randState == 'D':
    sLAB = "0"
    sLP = "0"
    sSAB = "x"
    sOP = "x"
    sD = "1"

  # Create the start of waveform JSONs
  # Wires and buses need to different starting and closing forms 
  wave0 = """{ "signal" : [
  {"name": "clk",  "wave": "lP" }, 
  {"name": "X",  "wave": "==.=", "data": ["0x0", "0x"""
  wave0 += randX
  wave0 += """", "0x4"], "period": 0.5},
  {"name": "Y",  "wave": "==.=", "data": ["0x0", "0x"""
  wave0 += randY
  wave0 += """", "0x7"], "period": 0.5},
  {"name": "S",  "wave": "01..", "period": 0.5},
  {}, {"name": "A",  "wave": "=.x.", "data": ["0x0"""
  wave0 += str(randA)
  wave0 += """"], "period": 0.5},
  {"name": "B",  "wave": "=.x.", "data": ["0x"""
  wave0 += str(randB)
  wave0 += """"], "period": 0.5},
  {"name": "P",  "wave": "=.x.", "data": ["0x0"""
  wave0 += str(randP)
  wave0 += """"], "period": 0.5},
  {}, {"name": "State",  "wave": "=.x.", "data": [" """
  wave0 += randState
  wave0 += """ "], "period": 0.5},
  {}, {"name": "LAB",  "wave":"""
  wave0 += ' "' + sLAB
  wave0 += """.x.", "period": 0.5},
  {"name": "LP",  "wave":"""
  wave0 += ' "' + sLP
  wave0 += """.x.", "period": 0.5},
  {"name": "SAB",  "wave":"""
  wave0 += ' "' + sSAB
  wave0 += """.x.", "period": 0.5},
  {"name": "OP",  "wave":"""
  wave0 += ' "' + sOP
  wave0 += """.x.", "period": 0.5},
  {"name": "D",  "wave":"""
  wave0 += ' "' + sD 
  wave0 += """.x.", "period": 0.5}
  ],  "config" : {"hscale":2}, "head":{"tick":0}} """


  data["params"]["waveform"] = wave0

  if randState == 'W':
    nextA = "0x0" + randX
    nextB = "0x" + randY
    nextP = "0x00"
    if randB == 0:
      nextState = 'D'
    elif randB % 2 == 1:
      nextState = 'A'
    else:
      nextState = 'S'
  elif randState == 'A':
    lshiftA = randA * 2
    rshiftB = randB // 2
    newP = randP + randA
    nextA = "0x0" + str(lshiftA)
    nextB = "0x" + str(rshiftB)
    nextP = "0x0" + str(newP)
    if randB == 0:
      nextState = 'D'
    elif randB % 2 == 1:
      nextState = 'A'
    else:
      nextState = 'S'
  elif randState == 'S':
    lshiftA = randA * 2
    rshiftB = randB // 2
    newP = randP + randA
    nextA = "0x0" + str(lshiftA)
    nextB = "0x" + str(rshiftB)
    nextP = "0x0" + str(randP)
    if randB == 0:
      nextState = 'D'
    elif randB % 2 == 1:
      nextState = 'A'
    else:
      nextState = 'S'
  else:
    nextA = "0x0" + str(randA)
    nextB = "0x" + str(randB)
    nextP = "0x0" + str(randP)
    nextState = 'W'

  if nextState == 'W':
    data["correct_answers"]["LAB1"] = "1"
    data["correct_answers"]["LP1"] = "1"
    data["correct_answers"]["SAB1"] = "0"
    data["correct_answers"]["OP1"] = "0"
    data["correct_answers"]["D1"] = "0"
  elif nextState == 'A':
    data["correct_answers"]["LAB1"] = "1"
    data["correct_answers"]["LP1"] = "1"
    data["correct_answers"]["SAB1"] = "1"
    data["correct_answers"]["OP1"] = "1"
    data["correct_answers"]["D1"] = "0"
  elif nextState == 'S':
    data["correct_answers"]["LAB1"] = "1"
    data["correct_answers"]["LP1"] = "0"
    data["correct_answers"]["SAB1"] = "1"
    data["correct_answers"]["OP1"] = "X"
    data["correct_answers"]["D1"] = "0"
  elif nextState == 'D':
    data["correct_answers"]["LAB1"] = "0"
    data["correct_answers"]["LP1"] = "0"
    data["correct_answers"]["SAB1"] = "X"
    data["correct_answers"]["OP1"] = "X"
    data["correct_answers"]["D1"] = "1"


  data["correct_answers"]["A1"] = nextA
  data["correct_answers"]["B1"] = nextB
  data["correct_answers"]["P1"] = nextP
  data["correct_answers"]["State1"] = nextState

  return data
