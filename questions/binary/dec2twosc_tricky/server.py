import random 
import string
import math
from random import choice

def generate(data): 
  # generate two random decimal values that can be represented in 5-bit two's comp
  dec0 = random.randint(1,15)
  dec1 = dec0
  while dec1 == dec0:
    dec1 = random.randint(1,15)

  data["params"]["dec0"] = dec0
  data["params"]["dec1"] = dec1

  bitstring0 = '{0:05b}'.format(dec0)
  bitstring1 = '{0:05b}'.format(dec1)

  # generate 5-bit strings to show student
  data["params"]["bitstring0"] = bitstring0
  data["params"]["bitstring1"] = bitstring1

  negdec0 = list("     ")
  flag = 0
  for x in range(5):
    if flag == 0 and bitstring0[4-x] == "1":
      flag = 1
      negdec0[4-x] = bitstring0[4-x]
    elif flag == 1 and bitstring0[4-x] == "1":
      negdec0[4-x] = "0"
    elif flag == 1 and bitstring0[4-x] == "0":
      negdec0[4-x] = "1"
    else:
      negdec0[4-x] = bitstring0[4-x]


  data["correct_answers"]["answer0"] = "".join(negdec0)
  data["correct_answers"]["answer1"] = bitstring1

  return data 
