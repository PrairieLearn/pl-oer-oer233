import json
import math
import random


def generate(data):
  A0 = ["09", "09", "09", "09", "12"]
  A1 = ["12", "12", "24", "24", "24", "24", "48", "48"]
  B0 = ["5", "5", "5", "2", "2"]
  B1 = ["2", "1", "1", "1", "1", "0", "0", "0"]
  P0 = ["00", "00", "09", "09", "09"]
  P1 = ["09", "09", "09", "09", "2D", "2D", "2D", "2D"]
  State0 = ["I", "A", "R", "L", "I"]
  State1 = ["R", "L", "I", "A", "R", "L", "I", "D"]

  data["params"]["waveform"] = [
  {"name": "clk",  "wave": "P......." }, 
  {"name": "X",  "wave": "==..............", "data": ["0", "9"], "period": 0.5, "editable": False},
  {"name": "Y",  "wave": "==..............", "data": ["0", "5"], "period": 0.5, "editable": False},
  {"name": "S",  "wave": "01.0............", "period": 0.5, "editable": False},
  {"name": "A",  "values": A0, "start_values": ["06","09","09"], "allowed_values": "hex", "bus_width": 2, "editable": True},
  {"name": "B",  "values": B0, "start_values": ["2","2","5"], "allowed_values": "hex", "editable": True},
  {"name": "P",  "values": P0, "start_values": ["0C","0C","0C"], "allowed_values": "hex", "bus_width": 2, "editable": True},
  {"name": "State",  "values": State0, "start_values": ["W","B","P"], "allowed_values": ["W", "B", "P", "D", "L", "R", "A", "I"], "editable": True},
  {"name": "LA",  "wave": "1.0.........1.0.", "period": 0.5, "editable": False},
  {"name": "LB",  "wave": "0.1.0.....1.0...", "period": 0.5, "editable": False},
  {"name": "LP",  "wave": "0...1.0.1.0.....", "period": 0.5, "editable": False},
  {"name": "SA",  "wave": "x...........1.x.", "period": 0.5, "editable": False},
  {"name": "SB",  "wave": "x.0.x.....1.x...", "period": 0.5, "editable": False},
  {"name": "OP",  "wave": "x...0.x.1.x.....", "period": 0.5, "editable": False},
  {"name": "D",  "wave": "0...............", "period": 0.5, "editable": False}
  ]




  data["params"]["waveform1"] = [
  {"name": "clk",  "wave": "P........", "editable": False}, 
  {"name": "X",  "wave": "=.................", "data": ["9"], "period": 0.5, "editable": False},
  {"name": "Y",  "wave": "=.................", "data": ["5"], "period": 0.5, "editable": False},
  {"name": "S",  "wave": "0.................", "period": 0.5, "editable": False},
  {"name": "A",  "values": A1, "start_values": ["12"], "allowed_values": "hex", "bus_width": 2, "editable": True},
  {"name": "B",  "values": B1, "start_values": ["2"], "allowed_values": "hex", "editable": True},
  {"name": "P",  "values": P1, "start_values": ["09"], "allowed_values": "hex", "bus_width": 2, "editable": True},
  {"name": "State",  "values": State1, "start_values": ["I"], "allowed_values": ["W", "B", "P", "D", "L", "R", "A", "I"], "editable": True},
  {"name": "LA",  "wave": "0...1.0.....1.0...", "period": 0.5, "editable": False},
  {"name": "LB",  "wave": "0.1.0.....1.0.....", "period": 0.5, "editable": False},
  {"name": "LP",  "wave": "0.......1.0.......", "period": 0.5, "editable": False},
  {"name": "SA",  "wave": "x...1.x.....1.x...", "period": 0.5, "editable": False},
  {"name": "SB",  "wave": "x.1.x.....1.x.....", "period": 0.5, "editable": False},
  {"name": "OP",  "wave": "x.......1.x.......", "period": 0.5, "editable": False},
  {"name": "D",  "wave": "0...............1.", "period": 0.5, "editable": False}
  ]

  return data