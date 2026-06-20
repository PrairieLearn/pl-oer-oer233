import random
import string
import math
import numpy as np

def generate(data):

  OPTIONS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 55, 56, 57]
  option = random.choice(OPTIONS)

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
  elif option == 55:
    data['params']['sb'] = 'correct="true"'
  elif option == 56:
    data['params']['lw'] = 'correct="true"'
  elif option == 57:
    data['params']['lb'] = 'correct="true"'
  elif option == 60:
    data['params']['neither'] = 'correct="true"'
  elif option == 61:
    data['params']['neither'] = 'correct="true"'
  elif option == 62:
    data['params']['neither'] = 'correct="true"'
  elif option == 65:
    data['params']['neither'] = 'correct="true"'
  else:
    option = random.randint(0,65)

  with open(f'specs/code{option}.c', 'r') as file:
    data['params']['c_code'] = file.read()
  with open(f'feedback/feedback{option}.txt', 'r') as file:
    data['params']['feedback'] = file.read()




  return data
