import json
import math
import random


def generate(data):
  x_val = random.randint(2,15)
  y_val = random.randint(7,15)
  p_val = 0

  x_init = x_val
  y_init = y_val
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

  A = []
  B = []
  P = []

  for ii in range(4):

    if y_val > 0:
      if y_val % 2 == 1:
        p_val = p_val + x_val
      x_val = x_val * 2
      y_val = y_val // 2

    A.append(f'{x_val:02x}')
    B.append(f'{y_val:01x}')
    P.append(f'{p_val:02x}')

  data["correct_answers"]["p-val"] = p_val

  data["params"]["waveform"] = [
    {"name": "X",  "wave": "==..........", "data": ["0x0", f'{x_hex}'], "period": 0.5, "editable": False},
    {"name": "Y",  "wave": "==..........", "data": ["0x0", f'{y_hex}'], "period": 0.5, "editable": False},
    {
      "name": "A",
      "start_values": ["00", f'{x_init:02x}'],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 2,
      "values": A,
    },
    {
      "name": "B",
      "start_values": ["0", f'{y_init:01x}'],
      "editable": True,
      "allowed_values": "hex",
      "values": B,
    },
    {
      "name": "P",
      "start_values": ["00", "00"],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 2,
      "values": P,
    },
  ]

  return data
