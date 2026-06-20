import random 
import string
import math

def generate(data): 

#Generate component latencies
   inst_mem = random.randint(2,10)
   reg_read = random.randint(1,5)
   if random.randint(0,5):
      alu = random.randint(2,10)
   else:
      alu = random.randint(30,40)
   reg_write = random.randint(1,5)
   data_mem = random.randint(2,10)
   decoder = random.randint(1,5)

   data["params"]["inst_mem"] = inst_mem
   data["params"]["reg_read"] = reg_read
   data["params"]["alu"] = alu
   data["params"]["reg_write"] = reg_write
   data["params"]["data_mem"] = data_mem
   data["params"]["decoder"] = decoder

   pc2adder = alu + alu
   pcbranch = inst_mem + alu
   pczero = inst_mem + reg_read + alu
   pclw = inst_mem + max(reg_read, decoder) + alu + data_mem + reg_write

   sclock = max(pc2adder, pcbranch, pczero, pclw)
   pclock = max(inst_mem, reg_read, decoder, alu, reg_write, data_mem)

   sthroughput = sclock * 100

   platency = pclock * 5
   pthroughput = pclock * (100 + 4)

#  uncomment this for quick answer checking
#   data["params"]["sclock"] = sclock
#   data["params"]["slatency"] = sclock
#   data["params"]["sthroughput"] = sthroughput
#   data["params"]["pclock"] = pclock
#   data["params"]["platency"] = platency
#   data["params"]["pthroughput"] = pclock

   data["correct_answers"]["sclock"] = sclock
   data["correct_answers"]["slatency"] = sclock
   data["correct_answers"]["sthroughput"] = sthroughput
   data["correct_answers"]["pclock"] = pclock
   data["correct_answers"]["platency"] = platency
   data["correct_answers"]["pthroughput"] = pthroughput

   return data 