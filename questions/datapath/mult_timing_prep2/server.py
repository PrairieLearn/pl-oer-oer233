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
  x_val = random.randint(2,15)
  y_val = random.randint(7,15)
  p_val = 0

  data["correct_answers"]["x-val"] = x_val
  data["correct_answers"]["y-val"] = y_val

  x_hex = hex(x_val)
  y_hex = hex(y_val)
  wave = '{ "signal" : ['
  wave += '{"name": "X",  "wave": "==..........", "data": ["0x0", "' + f'{x_hex}' + '"], "period": 0.5},'
  wave += '{"name": "Y",  "wave": "==..........", "data": ["0x0", "' + f'{y_hex}' + '"], "period": 0.5},'
  wave += '{}, {"name": "A",  "wave": "=.=.x.......", "data": ["0x00", "' + f'0x{x_val:02x}' + '"], "period": 0.5},'
  wave += '{"name": "B",  "wave": "=.=.x.......", "data": ["0x0", "' + f'{y_hex}' + '"], "period": 0.5},'
  wave += '{"name": "P",  "wave": "=.=.x.......", "data": ["0x00", "0x00"], "period": 0.5},'
  wave += '],  "config" : {"hscale":2}, "head":{"tick":0}} '


  data["params"]["waveform"] = wave

  for ii in range(4):

    if y_val > 0:
      if y_val % 2 == 1:
        p_val = p_val + x_val
      x_val = x_val * 2
      y_val = y_val // 2

    data["correct_answers"][f"A{ii+1}"] = f'0x{x_val:02x}'
    data["correct_answers"][f"B{ii+1}"] = hex(y_val)
    data["correct_answers"][f"P{ii+1}"] = f'0x{p_val:02x}'

  data["correct_answers"]["p-val"] = p_val

  return data
