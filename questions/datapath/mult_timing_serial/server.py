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
  {"name": "clk",  "wave": "lP......" }, 
  {"name": "X",  "wave": "==..............", "data": ["0x0", "0x9"], "period": 0.5},
  {"name": "Y",  "wave": "==..............", "data": ["0x0", "0x5"], "period": 0.5},
  {"name": "S",  "wave": "01.0............", "period": 0.5},
  {}, {"name": "A",  "wave": "=.=.=.x.........", "data": ["0x06","0x09","0x09"], "period": 0.5},
  {"name": "B",  "wave": "=.=.=.x.........", "data": ["0x2","0x2","0x5"], "period": 0.5},
  {"name": "P",  "wave": "=.=.=.x.........", "data": ["0x0c","0x0c","0x0c"], "period": 0.5},
  {}, {"name": "State",  "wave": "=.=.=.x.........", "data": ["W","B","P"], "period": 0.5},
  {}, {"name": "LA",  "wave": "1.0.........1.0.", "period": 0.5},
  {"name": "LB",  "wave": "0.1.0.....1.0...", "period": 0.5},
  {"name": "LP",  "wave": "0...1.0.1.0.....", "period": 0.5},
  {"name": "SA",  "wave": "x...........1.x.", "period": 0.5},
  {"name": "SB",  "wave": "x.........1.x...", "period": 0.5},
  {"name": "OP",  "wave": "x.......1.x.....", "period": 0.5},
  {"name": "D",  "wave": "0...............", "period": 0.5}
  ],  "config" : {"hscale":2}, "head":{"tick":0}} """

  wave1 = """{ "signal" : [
  {"name": "clk",  "wave": "lP......." }, 
  {"name": "X",  "wave": "=.................", "data": ["0x9"], "period": 0.5},
  {"name": "Y",  "wave": "=.................", "data": ["0x5"], "period": 0.5},
  {"name": "S",  "wave": "0.................", "period": 0.5},
  {}, {"name": "A",  "wave": "=.x...............", "data": ["0x12"], "period": 0.5},
  {"name": "B",  "wave": "=.x...............", "data": ["0x2"], "period": 0.5},
  {"name": "P",  "wave": "=.x...............", "data": ["0x09"], "period": 0.5},
  {}, {"name": "State",  "wave": "=.x...............", "data": ["I"], "period": 0.5},
  {}, 
  {"name": "LA",  "wave": "0...1.0.....1.0...", "period": 0.5},
  {"name": "LB",  "wave": "0.1.0.....1.0.....", "period": 0.5},
  {"name": "LP",  "wave": "0.......1.0.......", "period": 0.5},
  {"name": "SA",  "wave": "x...1.x.....1.x...", "period": 0.5},
  {"name": "SB",  "wave": "x.1.x.....1.x.....", "period": 0.5},
  {"name": "OP",  "wave": "x.......1.x.......", "period": 0.5},
  {"name": "D",  "wave": "0...............1.", "period": 0.5}
  ],  "config" : {"hscale":2}, "head":{"tick":7}} """

  data["params"]["waveform"] = wave0
  data["params"]["waveform1"] = wave1

  data["correct_answers"]["A1"] = "0x09"
  data["correct_answers"]["B1"] = "0x0"
  data["correct_answers"]["P1"] = "0x00"
  data["correct_answers"]["State1"] = "B"

  data["correct_answers"]["A2"] = "0x09"
  data["correct_answers"]["B2"] = "0x5"
  data["correct_answers"]["P2"] = "0x00"
  data["correct_answers"]["State2"] = "P"

  data["correct_answers"]["A3"] = "0x09"
  data["correct_answers"]["B3"] = "0x5"
  data["correct_answers"]["P3"] = "0x00"
  data["correct_answers"]["State3"] = "I"

  data["correct_answers"]["A4"] = "0x09"
  data["correct_answers"]["B4"] = "0x5"
  data["correct_answers"]["P4"] = "0x00"
  data["correct_answers"]["State4"] = "A"

  data["correct_answers"]["A5"] = "0x09"
  data["correct_answers"]["B5"] = "0x5"
  data["correct_answers"]["P5"] = "0x09"
  data["correct_answers"]["State5"] = "R"

  data["correct_answers"]["A6"] = "0x09"
  data["correct_answers"]["B6"] = "0x2"
  data["correct_answers"]["P6"] = "0x09"
  data["correct_answers"]["State6"] = "L"

  data["correct_answers"]["A7"] = "0x12"
  data["correct_answers"]["B7"] = "0x2"
  data["correct_answers"]["P7"] = "0x09"
  data["correct_answers"]["State7"] = "I"

  data["correct_answers"]["A8"] = "0x12"
  data["correct_answers"]["B8"] = "0x2"
  data["correct_answers"]["P8"] = "0x09"
  data["correct_answers"]["State8"] = "R"

  data["correct_answers"]["A9"] = "0x12"
  data["correct_answers"]["B9"] = "0x1"
  data["correct_answers"]["P9"] = "0x09"
  data["correct_answers"]["State9"] = "L"

  data["correct_answers"]["A10"] = "0x24"
  data["correct_answers"]["B10"] = "0x1"
  data["correct_answers"]["P10"] = "0x09"
  data["correct_answers"]["State10"] = "I"

  data["correct_answers"]["A11"] = "0x24"
  data["correct_answers"]["B11"] = "0x1"
  data["correct_answers"]["P11"] = "0x09"
  data["correct_answers"]["State11"] = "A"

  data["correct_answers"]["A12"] = "0x24"
  data["correct_answers"]["B12"] = "0x1"
  data["correct_answers"]["P12"] = "0x2D"
  data["correct_answers"]["State12"] = "R"

  data["correct_answers"]["A13"] = "0x24"
  data["correct_answers"]["B13"] = "0x0"
  data["correct_answers"]["P13"] = "0x2D"
  data["correct_answers"]["State13"] = "L"

  data["correct_answers"]["A14"] = "0x48"
  data["correct_answers"]["B14"] = "0x0"
  data["correct_answers"]["P14"] = "0x2D"
  data["correct_answers"]["State14"] = "I"

  data["correct_answers"]["A15"] = "0x48"
  data["correct_answers"]["B15"] = "0x0"
  data["correct_answers"]["P15"] = "0x2D"
  data["correct_answers"]["State15"] = "D"
  return data
