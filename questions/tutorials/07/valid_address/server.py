import random
import string
import math
from random import choice

def generate(data):
  for ii in range(4):
    addr = random.randint(0, pow(2,32) - 1)
    if addr % 4 == 0:  # check if address is divisible by 4
      data["params"]["addr"+str(ii)] = "{0:#0{1}x}".format(addr, 10)
      data["params"]["correct"+str(ii)] = "true"
    else:
      data["params"]["addr"+str(ii)] = "{0:#0{1}x}".format(addr, 10)
      data["params"]["correct"+str(ii)] = "false"

  # make sure at least one answer is correct
  addr = random.randint(0, pow(2,29) - 1) * 4
  data["params"]["addr4"] = "{0:#0{1}x}".format(addr, 10)
  data["params"]["correct4"] = "true"

  return data
