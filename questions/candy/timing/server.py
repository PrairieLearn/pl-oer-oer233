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

  ITERS = 18

  # Create the start of waveform JSONs
  # Wires and buses need to different starting and closing forms 
  wave_preamble = '{ "signal" : ['
  wave_clock = '{"name": "clk",  "wave": "lP......." },' # number of symbols in clk should be half of iters
  wave_n = '{ "name": "n",  "wave": "'
  wave_d = '{ "name": "d",  "wave": "'
  wave_A = '{"name": "A",  "wave": "1x......." },' # Appear as background behind answer entry
  wave_B = '{"name": "B",  "wave": "0x......." },' # Appear as background behind answer entry
  wave_C = '{"name": "C",  "wave": "0x......." },' # Appear as background behind answer entry
  wave_D = '{"name": "D",  "wave": "0x......." },' # Appear as background behind answer entry
  wave_E = '{"name": "E",  "wave": "0x......." },' # Appear as background behind answer entry
  wave_candy = '{"name": "c",  "wave": "0x......." }' # Appear as background behind answer entry
  wave_Ac = '{"name": "A",  "wave": "1' # c for correct answer waveform
  wave_Bc = '{"name": "B",  "wave": "0' # c for correct answer waveform
  wave_Cc = '{"name": "C",  "wave": "0' # c for correct answer waveform
  wave_Dc = '{"name": "D",  "wave": "0' # c for correct answer waveform
  wave_Ec = '{"name": "E",  "wave": "0' # c for correct answer waveform
  wave_candyc = '{"name": "c",  "wave": "0' # c for correct answer waveform

  # Create lists of values for waveforms
  n_vals = random.choices(wire_val, weights = [1,1], k = ITERS) # choose four random values for n, weight toward 0
  d_vals = random.choices(wire_val, weights = [1,1], k = ITERS) # choose four random values for d, weight toward 0

  # Convert initial values to JSON format
  wave_n = wave_n + n_vals[0]
  wave_d = wave_d + d_vals[0]

  A = '1'
  B = '0'
  C = '0'
  D = '0'
  E = '0'
  candy = '0'

  cycle = 0
  for ii in range(1,ITERS):
    if d_vals[ii] == '1' and n_vals[ii] == '1':
      choose = random.randint(0,1)
      if choose == 0:
        d_vals[ii] = '0'
      else:
        n_vals[ii] = '0'

    if d_vals[ii-1] == d_vals[ii]:
      wave_d = wave_d + '.'
    else:
      wave_d = wave_d + d_vals[ii]

    if n_vals[ii-1] == n_vals[ii]:
      wave_n = wave_n + '.'
    else:
      wave_n = wave_n + n_vals[ii]

    if (ii % 2) == 1 and ii != ITERS - 1:
      cycle = cycle + 1
      if A == '1':
        if d_vals[ii] == '0' and n_vals[ii] == '0':
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '.'
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          A = '0'
          B = '1'
          candy = '0'
          wave_Ac = wave_Ac + '0'
          wave_Bc = wave_Bc + '1'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '.'
        if d_vals[ii] == '1' and n_vals[ii] == '0':
          A = '0'
          C = '1'
          candy = '0'
          wave_Ac = wave_Ac + '0'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '1'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '.'
      elif B == '1':
        if d_vals[ii] == '0' and n_vals[ii] == '0':
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '.'
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          B = '0'
          C = '1'
          candy = '0'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '0'
          wave_Cc = wave_Cc + '1'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '.'
        if d_vals[ii] == '1' and n_vals[ii] == '0':
          B = '0'
          D = '1'
          candy = '1'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '0'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '1'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '1'
      elif C == '1':
        if d_vals[ii] == '0' and n_vals[ii] == '0':
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '.'
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          C = '0'
          D = '1'
          candy = '1'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '0'
          wave_Dc = wave_Dc + '1'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '1'
        if d_vals[ii] == '1' and n_vals[ii] == '0':
          C = '0'
          E = '1'
          candy = '1'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '0'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '1'
          wave_candyc = wave_candyc + '1'
      elif D == '1':
        if d_vals[ii] == '0' and n_vals[ii] == '0':
          D = '0'
          A = '1'
          candy = '0'
          wave_Ac = wave_Ac + '1'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '0'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '0'
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          D = '0'
          B = '1'
          candy = '0'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '1'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '0'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '0'
        if d_vals[ii] == '1' and n_vals[ii] == '0':
          D = '0'
          C = '1'
          candy = '0'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '1'
          wave_Dc = wave_Dc + '0'
          wave_Ec = wave_Ec + '.'
          wave_candyc = wave_candyc + '0'
      else:
        if d_vals[ii] == '0' and n_vals[ii] == '0':
          E = '0'
          B = '1'
          candy = '0'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '1'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '0'
          wave_candyc = wave_candyc + '0'
        if d_vals[ii] == '0' and n_vals[ii] == '1':
          E = '0'
          C = '1'
          candy = '0'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '1'
          wave_Dc = wave_Dc + '.'
          wave_Ec = wave_Ec + '0'
          wave_candyc = wave_candyc + '0'
        if d_vals[ii] == '1' and n_vals[ii] == '0':
          E = '0'
          D = '1'
          candy = '1'
          wave_Ac = wave_Ac + '.'
          wave_Bc = wave_Bc + '.'
          wave_Cc = wave_Cc + '.'
          wave_Dc = wave_Dc + '1'
          wave_Ec = wave_Ec + '0'
          wave_candyc = wave_candyc + '.'
      data["correct_answers"]["A" + str(cycle)] = A
      data["correct_answers"]["B" + str(cycle)] = B
      data["correct_answers"]["C" + str(cycle)] = C
      data["correct_answers"]["D" + str(cycle)] = D
      data["correct_answers"]["E" + str(cycle)] = E
      data["correct_answers"]["candy" + str(cycle)] = candy


  # Period: 0.5 makes the following signals change twice as often as clk, so they need twice as many values as clk
  wave_n = wave_n + '", "period": 0.5},'
  wave_d = wave_d + '", "period": 0.5},'
  wave_Ac = wave_Ac + '" },'
  wave_Bc = wave_Bc + '" },'
  wave_Cc = wave_Cc + '" },'
  wave_Dc = wave_Dc + '" },'
  wave_Ec = wave_Ec + '" },'
  wave_candyc = wave_candyc + '" }'

  wave_postlude = '],  "config" : {"hscale":1.5}, "head":{"tick":0}}'


  data["params"]["waveform"] = wave_preamble + wave_clock + wave_n + wave_d + '{},' + wave_A + '{},' + wave_B + '{},' + wave_C + '{},' + wave_D + '{},' + wave_E + '{},' + wave_candy + wave_postlude
  data["correct_answers"]["waveform"] = wave_preamble + wave_clock + wave_n + wave_d + wave_Ac + wave_Bc + wave_Cc + wave_Dc + wave_Ec + wave_candyc + wave_postlude

  return data
