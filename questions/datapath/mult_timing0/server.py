import json
import math
import random


def generate(data):
  A = ["09", "09", "03", "06", "0C", "18", "30", "30"]
  B = ["5", "5", "4", "2", "1", "0", "0", "0"]
  D = ["1", "0", "0", "0", "0", "0", "1", "0"]
  LAB = ["0", "1", "1", "1", "1", "1", "0", "1"]
  LP = ["0", "1", "1", "0", "0", "1", "0", "1"]
  OP = ["X", "0", "1", "X", "X", "1", "X", "0"]
  P = ["00", "00", "00", "03", "03", "03", "1B", "1B"]
  SAB = ["X", "0", "1", "1", "1", "1", "X", "0"]
  State = ["D", "W", "A", "S", "S", "A", "D", "W"]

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
      "allowed_values": ["W", "A", "S", "D"],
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

