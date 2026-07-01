import random

def _encode_binary(values):
  wave = [values[0]]
  for idx in range(1, len(values)):
    wave.append("." if values[idx] == values[idx - 1] else values[idx])
  return "".join(wave)


def _encode_bus(values):
  wave = ["="]
  data = [values[0]]
  for idx in range(1, len(values)):
    if values[idx] == values[idx - 1]:
      wave.append(".")
    else:
      wave.append("=")
      data.append(values[idx])
  return "".join(wave), data

def generate(data):
  ITERS = 16
  CYCLES = 8

  # Values to put in the wave portion of the JSON
  wire_val = ['0','1']

  # State values correspond to output values array
  states = ['A','B']
  outputs = ['0','1']

  # Create lists of values for waveforms
  i_vals = random.choices(wire_val, weights = [1,2], k = ITERS) # choose 12 random values for i, weight toward 1

  # Store output values for correct answers
  curr_states = []
  output_vals = []
  curr_state_idx = 0

  for ii in range(1, ITERS):
    # Save the next state and output values
    if ii % 2 == 1 and ii != ITERS - 1:
      curr_state_idx = (curr_state_idx + 1) % 2 if i_vals[ii] == '1' else curr_state_idx
      curr_states.append(states[curr_state_idx])
      output_vals.append(outputs[curr_state_idx])

  data["params"]["signals"] = [
      {"name": "clk", "wave": "P.......", "editable": False},
      {"name": "reset", "wave": "10..............", "period": 0.5, "editable": False},
      {"name": "i", "wave": _encode_binary(i_vals), "period": 0.5, "editable": False},
      {
          "name": "state",
          "values": curr_states,
          "allowed_values": states,
          "start_values": ['A'],
          "editable": True,
      },
      {
          "name": "output",
          "start_values": ["0"],
          "values": output_vals,
          "editable": True,
      },
    ]
  
  return data
