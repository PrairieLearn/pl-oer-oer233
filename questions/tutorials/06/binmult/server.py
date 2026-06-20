import random 
import string
import math
from random import choice

def generate(data): 
  # generate two random decimal values that can be represented in 5-bit two's comp
  mul0 = random.randint(1,15)
  mul1 = random.randint(2,15)

  bitstring0 = '{0:04b}'.format(mul0)
  bitstring1 = '{0:04b}'.format(mul1)

  # generate 5-bit strings to show student
  data["params"]["mul0"] = bitstring0
  data["params"]["mul1"] = bitstring1

  prod = mul0 * mul1

  data["correct_answers"]["product"] = '{0:08b}'.format(prod)

  return data 
