import random
import os

def generate(data):
    data['params']['problem'] = 'load_editor'

    typearray = [
      "char ",
      "int ",
      "int *",
      "char *",
    ]

    # idx = random.randint(0, 9)
    typeidx = random.randint(0, 1)
    datatype = typearray[typeidx]
    # hardcode index 5 and 6 in MIPS test
    idx = 5 if datatype != "char " else 6

    data['params']['idx'] = idx
    data['params']['datatype'] = datatype

    wordArray = [90, 81, 79, 91, 64, 74, 82, 75, 99, 101]
    xValue = 77

    xValue = wordArray[idx]

    data['params']['output'] = [str(xValue)]

    if datatype == "char ":
      data['params']['testType'] = 'byte'
    else:
      data['params']['testType'] = 'word'

    return data