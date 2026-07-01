import json
import math
import random


def generate(data):
  # values to put in the wave portion of the JSON
  wire_val = ['0','1']
  bus_sym = ['=','.']

  #strings for data portion of the JSON

  ITERS = 18

  # Create lists of values for waveforms
  n_vals = random.choices(wire_val, weights = [1,1], k = ITERS) # choose ITERS random values for n, weight toward 0
  d_vals = random.choices(wire_val, weights = [1,1], k = ITERS) # choose ITERS random values for d, weight toward 0

  A = []
  B = []
  C = []
  D = []
  E = []
  candy = ['0']
  state = 'A'

  cycle = 0
  for ii in range(1,ITERS):
    if d_vals[ii] == '1' and n_vals[ii] == '1':
      choose = random.randint(0,1)
      if choose == 0:
        d_vals[ii] = '0'
      else:
        n_vals[ii] = '0'

    if (ii % 2) == 1 and ii != ITERS - 1:
      if state == 'A':
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          state = 'B'
        elif d_vals[ii] == '1' and n_vals[ii] == '0':
          state = 'C'
      elif state == 'B':
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          state = 'C'
        elif d_vals[ii] == '1' and n_vals[ii] == '0':
          state = 'D'
      elif state == 'C':
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          state = 'D'
        elif d_vals[ii] == '1' and n_vals[ii] == '0':
          state = 'E'
      elif state == 'D':
        if d_vals[ii] == '0' and n_vals[ii] == '0':
          state = 'A'
        elif d_vals[ii] == '0' and n_vals[ii] == '1':
          state = 'B'
        elif d_vals[ii] == '1' and n_vals[ii] == '0':
          state = 'C'
      else:
        if d_vals[ii] == '0' and n_vals[ii] == '0':
          state = 'B'
        elif d_vals[ii] == '0' and n_vals[ii] == '1':
          state = 'C'
        elif d_vals[ii] == '1' and n_vals[ii] == '0':
          state = 'D'

      if state == 'A':
        A.append('1')
        B.append('0')
        C.append('0')
        D.append('0')
        E.append('0')
        candy.append('0')
      elif state == 'B':
        A.append('0')
        B.append('1')
        C.append('0')
        D.append('0')
        E.append('0')
        candy.append('0')
      elif state == 'C':
        A.append('0')
        B.append('0')
        C.append('1')
        D.append('0')
        E.append('0')
        candy.append('0')
      elif state == 'D':
        A.append('0')
        B.append('0')
        C.append('0')
        D.append('1')
        E.append('0')
        candy.append('1')
      else:
        A.append('0')
        B.append('0')
        C.append('0')
        D.append('0')
        E.append('1')
        candy.append('1')

  data["params"]["signals"] = [
    {"name": ["tspan", {"class": "h5"}, "clk"], "wave": "P........", "editable": False},
    {"name": ["tspan", {"class": "h5"}, "n"], "values": n_vals, "period": 0.5, "editable": False},
    {"name": ["tspan", {"class": "h5"}, "d"], "values": d_vals, "period": 0.5, "editable": False},
    {
      "name": ["tspan", {"class": "h5"}, "A"],
      "editable": True,
      "start_values": ['1'],
      "values": A,
    },
    {
      "name": ["tspan", {"class": "h5"}, "B"],
      "editable": True,
      "start_values": ['0'],
      "values": B,
    },
    {
      "name": ["tspan", {"class": "h5"}, "C"],
      "editable": True,
      "start_values": ['0'],
      "values": C,
    },
    {
      "name": ["tspan", {"class": "h5"}, "D"],
      "editable": True,
      "start_values": ['0'],
      "values": D,
    },
    {
      "name": ["tspan", {"class": "h5"}, "E"],
      "editable": True,
      "start_values": ['0'],
      "values": E,
    },
    {
      "name": ["tspan", {"class": "h5"}, "candy"],
      "editable": True,
      "values": candy,
    },
    ]

  return data
