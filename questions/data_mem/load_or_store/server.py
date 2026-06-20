import random
import string
import math
import numpy as np

def generate(data):

  option = random.randint(0,61)

  with open(f'specs/code{option}.c', 'r') as file:
    data['params']['c_code'] = file.read()
  with open(f'feedback/feedback{option}.txt', 'r') as file:
    data['params']['feedback'] = file.read()


  data['params']['lw'] = 'correct="false"'
  data['params']['sw'] = 'correct="false"'
  data['params']['lb'] = 'correct="false"'
  data['params']['sb'] = 'correct="false"'
  data['params']['neither'] = 'correct="false"'

  if option == 0:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 1:
    data['params']['neither'] = 'correct="true"'
  elif option == 2:
    data['params']['sw'] = 'correct="true"'
  elif option == 3:
    data['params']['lw'] = 'correct="true"'
  elif option == 4:
    data['params']['neither'] = 'correct="true"'
  elif option == 5:
    data['params']['neither'] = 'correct="true"'
  elif option == 6:
    data['params']['lw'] = 'correct="true"'
  elif option == 7:
    data['params']['lw'] = 'correct="true"'
  elif option == 8:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 9:
    data['params']['sw'] = 'correct="true"'
  elif option == 10:
    data['params']['sw'] = 'correct="true"'
  elif option == 11:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 12:
    data['params']['lw'] = 'correct="true"'
  elif option == 13:
    data['params']['sw'] = 'correct="true"'
  elif option == 14:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 15:
    data['params']['sw'] = 'correct="true"'
  elif option == 16:
    data['params']['lw'] = 'correct="true"'
  elif option == 17:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 18:
    data['params']['lw'] = 'correct="true"'
  elif option == 19:
    data['params']['lw'] = 'correct="true"'
  elif option == 20:
    data['params']['sw'] = 'correct="true"'
  elif option == 21:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 22:
    data['params']['lw'] = 'correct="true"'
  elif option == 23:
    data['params']['lw'] = 'correct="true"'
  elif option == 24:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 25:
    data['params']['lw'] = 'correct="true"'
    data['params']['sw'] = 'correct="true"'
  elif option == 26:
    data['params']['lw'] = 'correct="true"'
  elif option == 27:
    data['params']['sw'] = 'correct="true"'
  elif option == 28:
    data['params']['lb'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 29:
    data['params']['neither'] = 'correct="true"'
  elif option == 30:
    data['params']['sb'] = 'correct="true"'
  elif option == 31:
    data['params']['lb'] = 'correct="true"'
  elif option == 32:
    data['params']['neither'] = 'correct="true"'
  elif option == 33:
    data['params']['neither'] = 'correct="true"'
  elif option == 34:
    data['params']['lb'] = 'correct="true"'
  elif option == 35:
    data['params']['lb'] = 'correct="true"'
  elif option == 36:
    data['params']['lb'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 37:
    data['params']['sb'] = 'correct="true"'
  elif option == 38:
    data['params']['sb'] = 'correct="true"'
  elif option == 39:
    data['params']['lb'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 40:
    data['params']['lb'] = 'correct="true"'
  elif option == 41:
    data['params']['sb'] = 'correct="true"'
  elif option == 42:
    data['params']['lb'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 43:
    data['params']['sb'] = 'correct="true"'
  elif option == 44:
    data['params']['lb'] = 'correct="true"'
  elif option == 45:
    data['params']['lb'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 46:
    data['params']['lw'] = 'correct="true"'
  elif option == 47:
    data['params']['lw'] = 'correct="true"'
  elif option == 48:
    data['params']['sw'] = 'correct="true"'
  elif option == 49:
    data['params']['lw'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 50:
    data['params']['lw'] = 'correct="true"'
    data['params']['lb'] = 'correct="true"'
  elif option == 51:
    data['params']['lw'] = 'correct="true"'
    data['params']['lb'] = 'correct="true"'
  elif option == 52:
    data['params']['lw'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 53:
    data['params']['lb'] = 'correct="true"'
    data['params']['sb'] = 'correct="true"'
  elif option == 54:
    data['params']['lb'] = 'correct="true"'
    data['params']['lw'] = 'correct="true"'
  elif option == 55:
    data['params']['sb'] = 'correct="true"'
  elif option == 56:
    data['params']['lw'] = 'correct="true"'
  elif option == 57:
    data['params']['lb'] = 'correct="true"'
  elif option == 58:
    data['params']['neither'] = 'correct="true"'
  elif option == 59:
    data['params']['neither'] = 'correct="true"'
  elif option == 60:
    data['params']['neither'] = 'correct="true"'
  elif option == 61:
    data['params']['neither'] = 'correct="true"'
  elif option == 62:
    data['params']['neither'] = 'correct="true"'
  elif option == 63:
    data['params']['neither'] = 'correct="true"'
  elif option == 64:
    data['params']['neither'] = 'correct="true"'
  elif option == 65:
    data['params']['neither'] = 'correct="true"'


  return data
