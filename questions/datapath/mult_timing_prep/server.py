import random

def generate(data):
  randX = str(random.randint(1,9))
  randY = str(random.randint(1,9))
  randA = random.randint(0,4)
  randB = random.randint(0,15)
  if randB > 9:
    randB = 0
  randP = random.randint(0,4)
  randState = random.choice(['W','A','S','D'])

  if randState == 'W':
    sLAB = "1"
    sLP = "1"
    sSAB = "0"
    sOP = "0"
    sD = "0"
  elif randState == 'A':
    sLAB = "1"
    sLP = "1"
    sSAB = "1"
    sOP = "1"
    sD = "0"
  elif randState == 'S':
    sLAB = "1"
    sLP = "0"
    sSAB = "1"
    sOP = "x"
    sD = "0"
  elif randState == 'D':
    sLAB = "0"
    sLP = "0"
    sSAB = "x"
    sOP = "x"
    sD = "1"

  if randState == 'W':
    nextA = "0" + randX
    nextB = "" + randY
    nextP = "00"
    if randB == 0:
      nextState = 'D'
    elif randB % 2 == 1:
      nextState = 'A'
    else:
      nextState = 'S'
  elif randState == 'A':
    lshiftA = randA * 2
    rshiftB = randB // 2
    newP = randP + randA
    nextA = "0" + str(lshiftA)
    nextB = "" + str(rshiftB)
    nextP = "0" + str(newP)
    if randB == 0:
      nextState = 'D'
    elif randB % 2 == 1:
      nextState = 'A'
    else:
      nextState = 'S'
  elif randState == 'S':
    lshiftA = randA * 2
    rshiftB = randB // 2
    newP = randP + randA
    nextA = "0" + str(lshiftA)
    nextB = "" + str(rshiftB)
    nextP = "0" + str(randP)
    if randB == 0:
      nextState = 'D'
    elif randB % 2 == 1:
      nextState = 'A'
    else:
      nextState = 'S'
  else:
    nextA = "0" + str(randA)
    nextB = "" + str(randB)
    nextP = "0" + str(randP)
    nextState = 'W'

  if nextState == 'W':
    LAB1 = ["1"]
    LP1 = ["1"]
    SAB1 = ["0"]
    OP1 = ["0"]
    D1 = ["0"]
  elif nextState == 'A':
    LAB1 = ["1"]
    LP1 = ["1"]
    SAB1 = ["1"]
    OP1 = ["1"]
    D1 = ["0"]
  elif nextState == 'S':
    LAB1 = ["1"]
    LP1 = ["0"]
    SAB1 = ["1"]
    OP1 = ["X"]
    D1 = ["0"]
  elif nextState == 'D':
    LAB1 = ["0"]
    LP1 = ["0"]
    SAB1 = ["X"]
    OP1 = ["X"]
    D1 = ["1"]


  A1 = [nextA]
  B1 = [nextB]
  P1 = [nextP]
  State1 = [nextState]

  data["params"]["waveform"] = [
    {"name": "clk",  "wave": "P.", "editable": False}, 
    {"name": "X",  "wave": "==.=", "data": ["0x0", f"0x{randX}", "0x4"], "period": 0.5, "editable": False},
    {"name": "Y",  "wave": "==.=", "data": ["0x0", f"0x{randY}",  "0x7"], "period": 0.5, "editable": False},
    {"name": "S",  "wave": "01..", "period": 0.5, "editable": False},
    {
      "name": "A",
      "start_values": ["0"+str(randA)],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 2,
      "values": A1,
    },    
    {
      "name": "B",
      "start_values": [str(randB)],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 1,
      "values": B1,
    },    
    {
      "name": "P",
      "start_values": ["0"+str(randP)],
      "editable": True,
      "allowed_values": "hex",
      "bus_width": 2,
      "values": P1,
    },
    {
      "name": "State",
      "start_values": [randState],
      "editable": True,
      "allowed_values": ["W", "A", "S", "D"],
      "values": State1,
    },    
    {
      "name": "LAB",
      "start_values": [sLAB],
      "editable": True,
      "values": LAB1,
    },
    {
      "name": "LP",
      "start_values": [sLP],
      "editable": True,
      "values": LP1,
    },  
    {
      "name": "SAB",
      "start_values": [sSAB],
      "editable": True,
      "allowed_values": ["0","1","X"],
      "values": SAB1,
    },    
    {
      "name": "OP",
      "start_values": [sOP],
      "editable": True,
      "allowed_values": ["0","1","X"],
      "values": OP1,
    },    
    {
      "name": "D",
      "start_values": [sD],
      "editable": True,
      "values": D1,
    },    
  ]
  return data
