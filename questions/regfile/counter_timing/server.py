import random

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

  data["params"]["count1"] = [
    {"name": ["tspan", {"class": "h4"}, "clk"], "wave": "P.......", "editable": False},
    {"name": ["tspan", {"class": "h4"}, "reset"], "wave": "10..............", "period": 0.5, "editable": False},
    {
      "name": ["tspan", {"class": "error h4"}, "D"],
      "values": counter1D,
      "allowed_values": "hex",
      "period": 1,
      "editable": True,
    },
    {
      "name": ["tspan", {"class": "error h4"}, "Q"],
      "values": counter1Q,
      "allowed_values": "hex",
      "period": 1,
      "editable": True,
    },
  ]

  data["params"]["count4"] = [
    {"name": ["tspan", {"class": "h4"}, "clk"], "wave": "P.......", "editable": False},
    {"name": ["tspan", {"class": "h4"}, "reset"], "wave": "10..............", "period": 0.5, "editable": False},
    {
      "name": ["tspan", {"class": "error h4"}, "D"],
      "values": counter4D,
      "allowed_values": "hex",
      "period": 1,
      "editable": True,
    },
    {
      "name": ["tspan", {"class": "error h4"}, "Q"],
      "values": counter4Q,
      "allowed_values": "hex",
      "period": 1,
      "editable": True,
    },
  ]

  return data