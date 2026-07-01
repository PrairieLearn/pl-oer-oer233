import json
import math
import random


def generate(data):

  A = ["09", "09", "12", "12", "24", "24", "48", "48"]
  B = ["5", "5", "2", "2", "1", "1", "0", "0"]
  D = ["0", "0", "0", "0", "0", "0", "0", "1"]
  LAB = ["0", "1", "0", "1", "0", "1", "0", "0"]
  LP = ["0", "1", "0", "0", "0", "1", "0", "0"]
  OP = ["X", "1", "x", "X", "X", "1", "X", "X"]
  P = ["00", "00", "09", "09", "09", "09", "2D", "2D"]
  SAB = ["X", "1", "x", "1", "X", "1", "X", "X"]
  State = ["N", "A", "N", "S", "N", "A", "N", "D"]

  data["params"]["waveform"] = [
    {"name": "clk",  "wave": "P........", "editable": False}, 
    {"name": "X",  "wave": "==.=.=.=.=.=.=.=..", "data": ["0", "9", "4", "3", "8", "5", "2", "7", "2"], "period": 0.5, "editable": False},
    {"name": "Y",  "wave": "==.=.=.=.=.=.=.=..", "data": ["0", "5", "7", "4", "2", "8", "1", "8", "5"], "period": 0.5, "editable": False},
    {"name": "S",  "wave": "01................", "period": 0.5, "editable": False},
    {
      "name": "A",
      "start_values": ["00"],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 2,
      "values": A,
    },    
    {
      "name": "B",
      "start_values": ["0"],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 1,
      "values": B,
    },    
    {
      "name": "P",
      "start_values": ["00"],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 2,
      "values": P,
    },
    {
      "name": "State",
      "start_values": ["W"],
      "editable": True,
      "allowed_values": ["W", "N", "A", "S", "D"],
      "values": State,
    },    
    {
      "name": "LAB",
      "start_values": ["1"],
      "editable": True,
      "values": LAB,
    },
    {
      "name": "LP",
      "start_values": ["1"],
      "editable": True,
      "values": LP,
    },  
    {
      "name": "SAB",
      "start_values": ["0"],
      "editable": True,
      "allowed_values": ["0","1","X"],
      "values": SAB,
    },    
    {
      "name": "OP",
      "start_values": ["0"],
      "editable": True,
      "allowed_values": ["0","1","X"],
      "values": OP,
    },    
    {
      "name": "D",
      "start_values": ["0"],
      "editable": True,
      "values": D,
    },    
  ]

  return data
