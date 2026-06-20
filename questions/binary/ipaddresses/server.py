import random 
import string
import math
from random import choice

def generate(data): 
  # generate random ip address portions and perform bitmask
  ipaddress = [192, 168, 0, 0]
  ipaddress[2] = random.randint(0,255)
  ipaddress[3] = random.randint(0,255)

  data["params"]["ip0"] = str(ipaddress[3])
  data["params"]["ip1"] = str(ipaddress[2])
  
  subnet = [255, 255, 255, 0]

  subnet[3] = random.randint(1,255)

  data["params"]["subnet"] = str(subnet[3])

  network_addr = [0, 0, 0, 0]
  correct0 = ''

  for x in range(4):
    network_addr[x] = ipaddress[x] & subnet[x]
    correct0 = correct0 + str(network_addr[x])
    if x < 3:
      correct0 = correct0 + "."

  data["correct_answers"]["network0"] = str(network_addr[0])
  data["correct_answers"]["network1"] = str(network_addr[1])
  data["correct_answers"]["network2"] = str(network_addr[2])
  data["correct_answers"]["network3"] = str(network_addr[3])

  #generate random ip address portions for broadcast address
  
  network_addr[0] = random.randint(0,255)
  network_addr[1] = random.randint(0,255)
  network_addr[2] = 0
  network_addr[3] = 0

  data["params"]["networkaddr3"] = str(network_addr[0])
  data["params"]["networkaddr2"] = str(network_addr[1])

  subnet[0] = random.randint(0,255)
  subnet[1] = random.randint(0,255)
  subnet[2] = 0
  subnet[3] = 0

  data["params"]["subnet3"] = str(subnet[0])
  data["params"]["subnet2"] = str(subnet[1])

  broadcast = [0, 0, 0, 0]
  correct1 = ''
  for x in range(4):
    broadcast[x] = (network_addr[x] | ~subnet[x]) & 0xff
    correct1 = correct1 + str(broadcast[x])
    if x < 3:
      correct1 = correct1 + "."

  data["correct_answers"]["broadcast0"] = str(broadcast[0])
  data["correct_answers"]["broadcast1"] = str(broadcast[1])
  data["correct_answers"]["broadcast2"] = str(broadcast[2])
  data["correct_answers"]["broadcast3"] = str(broadcast[3])

  return data 
