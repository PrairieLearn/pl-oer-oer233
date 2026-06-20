import random

HEX_VALUES = list("0123456789ABCDEF")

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

def _hex(value):
  hex_value = hex(value)
  return hex_value[2:]

def generate(data):

  counter1D = []
  counter1Q = []
  counter4D = []
  counter4Q = []
  for ii in range(8):
    counter1D.append(_hex(ii+1))
    counter1Q.append(_hex(ii))
    counter4D.append(_hex((ii+1)*4  & 15))
    counter4Q.append(_hex(ii*4 & 15))

  c1d_wave, c1d_data = _encode_bus(counter1D)
  c1q_wave, c1q_data = _encode_bus(counter1Q)
  c4d_wave, c4d_data = _encode_bus(counter4D)
  c4q_wave, c4q_data = _encode_bus(counter4Q)

  data["params"]["count1"] = [
    {"name": "clk", "wave": "lP......", "editable": False},
    {"name": "reset", "wave": "10..............", "period": 0.5, "editable": False},
    {
      "name": "D",
      "wave": "x" * 8,
      "correct_wave": c1d_wave,
      "correct_answers": c1d_data,
      "allowed_values": HEX_VALUES,
      "period": 1,
      "editable": True,
    },
    {
      "name": "Q",
      "wave": "x" * 8,
      "correct_wave": c1q_wave,
      "correct_answers": c1q_data,
      "allowed_values": HEX_VALUES,
      "period": 1,
      "editable": True,
    },
  ]

  data["params"]["count4"] = [
    {"name": "clk", "wave": "lP......", "editable": False},
    {"name": "reset", "wave": "10..............", "period": 0.5, "editable": False},
    {
      "name": "D",
      "wave": "x" * 8,
      "correct_wave": c4d_wave,
      "correct_answers": c4d_data,
      "allowed_values": HEX_VALUES,
      "period": 1,
      "editable": True,
    },
    {
      "name": "Q",
      "wave": "x" * 8,
      "correct_wave": c4q_wave,
      "correct_answers": c4q_data,
      "allowed_values": HEX_VALUES,
      "period": 1,
      "editable": True,
    },
  ]

  return data