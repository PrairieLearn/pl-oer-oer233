import json
import math
import random


def generate(data):
  A = ["09", "09"]
  B = ["2", "5"]
  P = ["0c", "0c"]
  State = ["B", "P"]

  data["params"]["waveform"] = [
  {"name": "clk",  "wave": "P.." }, 
  {"name": "X",  "wave": "==....", "data": ["0", "9"], "period": 0.5, "editable": False},
  {"name": "Y",  "wave": "==....", "data": ["0", "5"], "period": 0.5, "editable": False},
  {"name": "S",  "wave": "01.0..", "period": 0.5, "editable": False},
  {"name": "A",  "values": A, "start_values": ["06"], "allowed_values": "hex", "bus_width": 2, "editable": True},
  {"name": "B",  "values": B, "start_values": ["2"], "allowed_values": "hex", "editable": True},
  {"name": "P",  "values": P, "start_values": ["0C"], "allowed_values": "hex", "bus_width": 2, "editable": True},
  {"name": "State",  "values": State, "start_values": ["W"], "allowed_values": ["W", "B", "P", "D", "L", "R", "A", "I"], "editable": True},
  {"name": "LA",  "wave": "1.0...", "period": 0.5, "editable": False},
  {"name": "LB",  "wave": "0.1.0.", "period": 0.5, "editable": False},
  {"name": "LP",  "wave": "0...1.", "period": 0.5, "editable": False},
  {"name": "SA",  "wave": "0.x...", "period": 0.5, "editable": False},
  {"name": "SB",  "wave": "x.0.x.", "period": 0.5, "editable": False},
  {"name": "OP",  "wave": "x...0.", "period": 0.5, "editable": False},
  {"name": "D",  "wave": "0.....", "period": 0.5, "editable": False}
  ]



  return data