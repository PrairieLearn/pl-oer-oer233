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

  ITERS = 8

  flag = 0
  while flag == 0:
    # Create lists of values for waveforms
    reset_vals = random.choices(wire_val, weights = [5,1], k = ITERS) # choose random values for D, weight toward 0
    en_vals = random.choices(wire_val, weights = [1,3], k = ITERS) # choose random values for en, weight toward 1
    D_vals = random.choices(wire_val, weights = [1,3], k = ITERS) # choose random values for reset, weight toward 1

    reset_vals[0] = '1'
    # Convert initial values to JSON format
    Qa = '0'
    Qaplus = '0'
    Qs = '0'
    Qsplus = '0'
    Qa_vals = []
    Qs_vals = []

    for ii in range(1,ITERS):
      if (ii % 2) == 0:
        if reset_vals[ii+1] == '1':
          Qaplus = '0'
      elif (ii % 2) == 1 and ii != ITERS - 1:
        if reset_vals[ii] == '0' and reset_vals[ii+1] == '0':
          if en_vals[ii] == '1':
            Qaplus = D_vals[ii]
          else:
            Qaplus = Qa
        elif reset_vals[ii] == '1':
          Qaplus = '0'
        elif reset_vals[ii] == '0' and reset_vals[ii+1] =='1':
          Qaplus = '0'
        if reset_vals[ii] == '0':
          if en_vals[ii] == '1':
            Qsplus = D_vals[ii]
          else:
            Qsplus = Qs
        else:
          Qsplus = '0'
      if Qs != Qa:
        flag = 1
      Qa_vals.append(Qa)
      Qs_vals.append(Qs)

      Qa = Qaplus
      Qs = Qsplus

  data["params"]["async_signals"] = [
    {"name": ["tspan", {"class": "h4"}, "clk"], "wave": "P...", "editable": False},
    {"name": ["tspan", {"class": "h4"}, "reset"], "wave": _encode_binary(reset_vals), "period": 0.5, "editable": False},
    {"name": ["tspan", {"class": "h4"}, "en"], "wave": _encode_binary(en_vals), "period": 0.5, "editable": False},
    {"name": ["tspan", {"class": "error h4"}, "D"], "wave": _encode_binary(D_vals), "period": 0.5, "editable": False},
    {
      "name": ["tspan", {"class": "error h4"}, "Q"],
      "start_values": ["0"],
      "editable": True,
      "values": Qa_vals,
      "period": 0.5,
    },
    ]

  data["params"]["sync_signals"] = [
    {"name": ["tspan", {"class": "h4"}, "clk"], "wave": "P...", "editable": False},
    {"name": ["tspan", {"class": "h4"}, "reset"], "wave": _encode_binary(reset_vals), "period": 0.5, "editable": False},
    {"name": ["tspan", {"class": "h4"}, "en"], "wave": _encode_binary(en_vals), "period": 0.5, "editable": False},
    {"name": ["tspan", {"class": "error h4"}, "D"], "wave": _encode_binary(D_vals), "period": 0.5, "editable": False},
    {
      "name": ["tspan", {"class": "error h4"}, "Q"],
      "start_values": ["0"],
      "editable": True,
      "values": Qs_vals,
      "period": 0.5,
    },
    ]

  return data
