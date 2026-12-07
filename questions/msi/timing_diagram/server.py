import json
import math
import random

def get_writeback_output(state, input_val):
  return '1' if state == 'M' and (input_val == 'evict' or input_val == 'GETS') else '0' 

def get_source_output(state, input_val):
  return '1' if state == 'M' and (input_val == 'GETX' or input_val == 'GETS') else '0' 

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

  # Initialize wave
  wave_proc = "x"
  wave_bus = "x"

  # Decide up front which input slots drive proc (1) or bus (0)
  num_slots = len([ii for ii in range(1, ITERS) if ii % 2 == 1 and ii != ITERS - 1])
  slot_choices = []
  prev_wire_val_idx = 0
  for _ in range(num_slots):
    wire_val_idx = 0 if random.randint(0, 12) < WEIGHT else 1

    # To prevent multiple bus inputs in a row
    if RESTRICT_BUS_INPUT and prev_wire_val_idx == 0 and wire_val_idx == 0:
      wire_val_idx = 1
    prev_wire_val_idx = wire_val_idx
    slot_choices.append(wire_val_idx)

  # Make sure bus gets at least one value. All other slots are proc here, so
  # this can't create back-to-back bus inputs. Slot 0 stays proc, as above.
  if 0 not in slot_choices:
    slot_choices[random.randint(1, num_slots - 1)] = 0

  curr_state = 'I'
  for ii in range(1, ITERS):    
    # Build input wave and store output values
    # on odd ii values, so transitions can happen
    # on positive clock edge
    if ii % 2 == 1 and ii != ITERS - 1:  
      wire_val_idx = slot_choices.pop(0)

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

  wave_proc = wave_proc + 'x'
  wave_bus = wave_bus + 'x'

  data["params"]["waveform"] = [
    {"name": "clk",  "wave": "P.....", "editable": False},
    {"name": "proc", "wave": wave_proc, "data": proc_data, "period": 0.5, "editable": False},
    {"name": "bus", "wave": wave_bus, "data": bus_data, "period": 0.5, "editable": False},
    {"name": "State",  "values": curr_states, "start_values": ["I"], "editable": True, "allowed_values": ["I", "S", "M"]},
    {"name": "Writeback",  "values": writeback_outputs, "start_values": ["0"], "editable": True},
    {"name": "Source",  "values": source_outputs, "start_values": ["0"], "editable": True},
  ]

  return data
