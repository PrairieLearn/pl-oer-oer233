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

  # Create the start of waveform JSONs
  # Wires and buses need to different starting and closing forms 
  wave0 = """{ "signal" : [
  {"name": "clk",  "wave": "lP......." }, 
  {"name": "X",  "wave": "==.=.=.=.=.=.=.=..", "data": ["0x0", "0x9", "0x4", "0x3", "0x8", "0x5", "0x2", "0x7", "0x2"], "period": 0.5},
  {"name": "Y",  "wave": "==.=.=.=.=.=.=.=..", "data": ["0x0", "0x5", "0x7", "0x4", "0x2", "0x8", "0x1", "0x8", "0x5"], "period": 0.5},
  {"name": "S",  "wave": "01................", "period": 0.5},
  {}, {"name": "A",  "wave": "=.x...............", "data": ["0x00"], "period": 0.5},
  {"name": "B",  "wave": "=.x...............", "data": ["0x0"], "period": 0.5},
  {"name": "P",  "wave": "=.x...............", "data": ["0x00"], "period": 0.5},
  {}, {"name": "State",  "wave": "=.x...............", "data": ["W"], "period": 0.5},
  {}, {"name": "LAB",  "wave": "1.x...............", "period": 0.5},
  {"name": "LP",  "wave": "1.x...............", "period": 0.5},
  {"name": "SAB",  "wave": "0.x...............", "period": 0.5},
  {"name": "OP",  "wave": "0.x...............", "period": 0.5},
  {"name": "D",  "wave": "0.x...............", "period": 0.5}
  ],  "config" : {"hscale":2}, "head":{"tick":0}} """


  data["params"]["waveform"] = wave0

  data["correct_answers"]["A1"] = "0x09"
  data["correct_answers"]["B1"] = "0x5"
  data["correct_answers"]["P1"] = "0x00"
  data["correct_answers"]["State1"] = "N"
  data["correct_answers"]["LAB1"] = "0"
  data["correct_answers"]["LP1"] = "0"
  data["correct_answers"]["SAB1"] = "X"
  data["correct_answers"]["OP1"] = "X"
  data["correct_answers"]["D1"] = "0"

  data["correct_answers"]["A2"] = "0x09"
  data["correct_answers"]["B2"] = "0x5"
  data["correct_answers"]["P2"] = "0x00"
  data["correct_answers"]["State2"] = "A"
  data["correct_answers"]["LAB2"] = "1"
  data["correct_answers"]["LP2"] = "1"
  data["correct_answers"]["SAB2"] = "1"
  data["correct_answers"]["OP2"] = "1"
  data["correct_answers"]["D2"] = "0"

  data["correct_answers"]["A3"] = "0x12"
  data["correct_answers"]["B3"] = "0x2"
  data["correct_answers"]["P3"] = "0x09"
  data["correct_answers"]["State3"] = "N"
  data["correct_answers"]["LAB3"] = "0"
  data["correct_answers"]["LP3"] = "0"
  data["correct_answers"]["SAB3"] = "x"
  data["correct_answers"]["OP3"] = "x"
  data["correct_answers"]["D3"] = "0"

  data["correct_answers"]["A4"] = "0x12"
  data["correct_answers"]["B4"] = "0x2"
  data["correct_answers"]["P4"] = "0x09"
  data["correct_answers"]["State4"] = "S"
  data["correct_answers"]["LAB4"] = "1"
  data["correct_answers"]["LP4"] = "0"
  data["correct_answers"]["SAB4"] = "1"
  data["correct_answers"]["OP4"] = "X"
  data["correct_answers"]["D4"] = "0"

  data["correct_answers"]["A5"] = "0x24"
  data["correct_answers"]["B5"] = "0x1"
  data["correct_answers"]["P5"] = "0x09"
  data["correct_answers"]["State5"] = "N"
  data["correct_answers"]["LAB5"] = "0"
  data["correct_answers"]["LP5"] = "0"
  data["correct_answers"]["SAB5"] = "X"
  data["correct_answers"]["OP5"] = "X"
  data["correct_answers"]["D5"] = "0"

  data["correct_answers"]["A6"] = "0x24"
  data["correct_answers"]["B6"] = "0x1"
  data["correct_answers"]["P6"] = "0x09"
  data["correct_answers"]["State6"] = "A"
  data["correct_answers"]["LAB6"] = "1"
  data["correct_answers"]["LP6"] = "1"
  data["correct_answers"]["SAB6"] = "1"
  data["correct_answers"]["OP6"] = "1"
  data["correct_answers"]["D6"] = "0"

  data["correct_answers"]["A7"] = "0x48"
  data["correct_answers"]["B7"] = "0x0"
  data["correct_answers"]["P7"] = "0x2D"
  data["correct_answers"]["State7"] = "N"
  data["correct_answers"]["LAB7"] = "0"
  data["correct_answers"]["LP7"] = "0"
  data["correct_answers"]["SAB7"] = "X"
  data["correct_answers"]["OP7"] = "X"
  data["correct_answers"]["D7"] = "0"

  data["correct_answers"]["A8"] = "0x48"
  data["correct_answers"]["B8"] = "0x0"
  data["correct_answers"]["P8"] = "0x2D"
  data["correct_answers"]["State8"] = "D"
  data["correct_answers"]["LAB8"] = "0"
  data["correct_answers"]["LP8"] = "0"
  data["correct_answers"]["SAB8"] = "X"
  data["correct_answers"]["OP8"] = "X"
  data["correct_answers"]["D8"] = "1"

  return data
