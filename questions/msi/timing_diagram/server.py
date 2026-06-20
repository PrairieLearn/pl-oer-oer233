import json
import math
import random

def build_table_input(name, ii):
  return f'\
    <td style="text-align: center;"> \
      <pl-string-input \
        answers-name="{name + str(ii)}" \
        display="inline" \
        remove-spaces="true" \
        size="4" \
        show-help-text="false" \
      ></pl-string-input> \
    </td>'
    
def build_question_table(num_rows):
  start = \
    '<table class="table table-striped table-bordered table-condensed" \
    style="width:50%;  margin: 0 auto">'
  end = '</tbody></table>'
  table_head = \
    '<thead> \
      <tr> \
        <th style="width: 20%; text-align: center;">Clock</th> \
        <th style="width: 40%; text-align: center;">Current State</th> \
        <th style="width: 40%; text-align: center;">Writeback</th> \
        <th style="width: 40%; text-align: center;">Source</th> \
      </tr> \
    </thead>\
    <tbody>\
    <td style="text-align: center;">0</td> \
    <td style="text-align: center;">I</td> \
    <td style="text-align: center;">0</td> \
    <td style="text-align: center;">0</td>'
  
  table_rows = []
  for ii in range(num_rows):
    table_rows.append(
      f'<tr> \
          <td style="text-align: center;">{ii+1}</td> \
          {build_table_input("curr_state", ii)} \
          {build_table_input("writeback", ii)} \
          {build_table_input("source", ii)} \
        </tr>'
    )
  
  return start + table_head + "".join(table_rows) + end

def get_writeback_output(state, input_val):
  return '1' if state == 'M' and (input_val == 'evict' or input_val == 'GETS') else '0' 

def get_source_output(state, input_val):
  return '1' if state == 'M' and (input_val == 'GETX' or input_val == 'GETS') else '0' 

##########################################################
##GOAL IS TO CREATE A JSON THAT LOOKS LIKE THE FOLLOWING##
##########################################################
# {
#   signal: [
#     {name: "clk", wave: "lP....."},
#     {name: "reset",  "wave": "10............", "period": 0.5},
#     {name: "proc", wave: "x=.x.=.x.=.x.=", data: ["load", "load", "store", "evict"], period: 0.5},
#     {name: "bus", wave: "x..=.x.=.x.=.x", data: ["GETS", "GETX", "UPGRADE"], period: 0.5}
#   ],
#   config: {hscale: 1.5},
#   head: {tick: 0}
# }
#
def generate(data):
  ITERS = 12 # Number of values in our diagram for each wave
  WEIGHT = 8 # Weight for wire_val preference. < 6 has more preference to proc inputs
  RESTRICT_BUS_INPUT = True # Prevents multiple bus inputs in a row

  # Values to put in the input wave portions of the JSON
  wire_val = ['x', '=']
  proc_val = ['load','store', 'evict']
  bus_val = ['GETS', 'GETX', 'UPGRADE']

  # State values correspond to output values array
  transitions = {
    'I': {
      'load': 'S',
      'store': 'M',
      'evict': 'I',
      'GETS': 'I',
      'GETX': 'I',
      'UPGRADE': 'I',
    },
    'S': {
      'load': 'S',
      'store': 'M',
      'evict': 'I',
      'GETS': 'S',
      'GETX': 'I',
      'UPGRADE': 'I',
    },
    'M': {
      'load': 'M',
      'store': 'M',
      'evict': 'I',
      'GETS': 'S',
      'GETX': 'I',
      'UPGRADE': 'Error',
    },
  }

  # Create the start of waveform JSONs
  # Wires and buses need to different starting and closing forms 
  wave_preamble = '{"signal": ['
  wave_clock = '{"name": "clk",  "wave": "lP...."},' # number of symbols in clk should be half of iters
  wave_reset = '{"name": "reset",  "wave": "10..........", "period": 0.5},'
  wave_proc = '{"name": "proc", "wave": "'
  wave_bus = '{"name": "bus", "wave": "'
  wave_state = '{ "name": "State",  "wave": "=xxxxx", "data": ["I"]},'
  wave_writeback = '{ "name": "Writeback",  "wave": "0xxxxx"},'
  wave_source = '{ "name": "Source",  "wave": "0xxxxx"}'

  # Create lists of values for waveforms
  proc_vals = random.choices(proc_val, weights = [1,2,1], k = ITERS) # choose random values for proc
  bus_vals = random.choices(bus_val, weights = [2,1,1], k = ITERS) # choose random values for bus

  # Store output values for correct answers
  writeback_outputs = []
  source_outputs = []
  curr_states = []

  # Store data values for input waveforms 
  proc_data = []
  bus_data = []

  # Convert initial values to JSON format
  wave_proc = wave_proc + "x"
  wave_bus = wave_bus + "x"
  
  # Make sure we don't have multiple bus input values in a row
  prev_wire_val_idx = 0
  
  curr_state = 'I'
  for ii in range(1, ITERS):    
    # Build input wave and store output values
    # on odd ii values, so transitions can happen
    # on positive clock edge
    if ii % 2 == 1 and ii != ITERS - 1:  
      wire_val_idx = 0 if random.randint(0, 12) < WEIGHT else 1

      # To prevent multiple bus inputs in a row
      if RESTRICT_BUS_INPUT and prev_wire_val_idx == 0 and wire_val_idx == 0:
        wire_val_idx = 1
      prev_wire_val_idx = wire_val_idx

      wave_proc = wave_proc + wire_val[wire_val_idx] + '.'
      wave_bus = wave_bus + wire_val[not wire_val_idx] + '.'

      input_val = proc_vals.pop() if wire_val_idx == 1 else bus_vals.pop()
      
      # Edge case in protocol, handle by randomly assigning input_val to GETS or GETX
      if curr_state == 'M' and input_val == 'UPGRADE':
        input_val = bus_val[random.randint(0,1)]

      writeback_outputs.append(get_writeback_output(curr_state, input_val))
      source_outputs.append(get_source_output(curr_state, input_val))
      curr_state = transitions[curr_state][input_val]
      curr_states.append(curr_state)

      # Add to data array to build wave signals in wavedrom
      if wire_val_idx == 1:
        proc_data.append(input_val)
      else:
        bus_data.append(input_val)

  # Period: 0.5 makes the following signals change twice as often as clk, so they need twice as many values as clk
  wave_proc = wave_proc + 'x", data: ' + str(proc_data) + ', "period": 0.5},'
  wave_bus = wave_bus + 'x", data: ' + str(bus_data) + ', "period": 0.5},'
  wave_postlude = '],  "config" : {"hscale":1.5}, "head": {"tick": 0} }'

  data["params"]["waveform"] = wave_preamble + wave_clock + wave_reset + wave_proc + wave_bus + wave_state + wave_writeback + wave_source + wave_postlude
  data["params"]["question_table"] = build_question_table(ITERS // 2 - 1)
    
  for ii in range(ITERS // 2 - 1):
    data["correct_answers"]["writeback" + str(ii)] = writeback_outputs[ii]
    data["correct_answers"]["source" + str(ii)] = source_outputs[ii]
    data["correct_answers"]["curr_state" + str(ii)] = curr_states[ii]
  
  return data
