import random
import string
import math
import numpy as np
def generate(data):
  misses = random.randint(50, 100)
  accesses = random.randint(300,1000)
  size1 = 2**random.randint(5,9)
  size2 = 2**random.randint(2,5)
  block = 2**random.randint(3,5)

  data["params"]["accesses"] = accesses
  data["params"]["misses"] = misses
  data["params"]["size1"] = size1
  data["params"]["size2"] = size2
  data["params"]["block"] = block

  data["correct_answers"]["accesses2"] = misses

  return data