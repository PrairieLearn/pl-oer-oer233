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
  # values to put in the wave portion of the JSON
  wire_val = ['0','1']
  bus_sym = ['=','.']

  #strings for data portion of the JSON

  ITERS = 16

  # Create lists of values for waveforms
  reset_vals = random.choices(wire_val, weights = [3,1], k = ITERS) # choose random values for en, weight toward 1
  en_vals = random.choices(wire_val, weights = [1,3], k = ITERS) # choose random values for en, weight toward 1
  D_vals = random.choices(wire_val, weights = [1,1], k = ITERS) # choose random values for reset, weight toward 1

  # Convert initial values to JSON format

  Q = '0'
  Qplus = '0'
  Q_vals = []

  for ii in range(1,ITERS):
    if (ii % 2) == 1 and ii != ITERS - 1:
      if reset_vals[ii] == "1":
        Qplus = '0'
      elif en_vals[ii] == '1':
        Qplus = D_vals[ii]
      else:
        Qplus = Q
      Q = Qplus
      Q_vals.append(Q)

  data["params"]["dff_signals"] = [
    {"name": ["tspan", {"class": "h4"}, "clk"], "wave": "P.......", "editable": False},
    {"name": ["tspan", {"class": "h4"}, "reset"], "wave": _encode_binary(reset_vals), "period": 0.5, "editable": False},
    {"name": ["tspan", {"class": "h4"}, "en"], "wave": _encode_binary(en_vals), "period": 0.5, "editable": False},
    {"name": ["tspan", {"class": "error h4"}, "D"], "wave": _encode_binary(D_vals), "period": 0.5, "editable": False},
    {
      "name": ["tspan", {"class": "error h4"}, "Q"],
      "start_values": ["0"],
      "editable": True,
      "values": Q_vals,
      "period": 1,
    },
    ]
  return data
