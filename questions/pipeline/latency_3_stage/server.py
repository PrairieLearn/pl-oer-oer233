import random 
import string
import math

def generate(data): 

#Generate component latencies
   mem = random.randint(4,10)
   reg_read = random.randint(2,5)
   alu = random.randint(2,10)
   adder = random.randint(2,4)
   reg_write = random.randint(2,5)
   decoder = random.randint(2, 10)

   data["params"]["mem"] = mem
   data["params"]["reg_read"] = reg_read
   data["params"]["alu"] = alu
   data["params"]["adder"] = adder
   data["params"]["reg_write"] = reg_write
   data["params"]["decoder"] = decoder

   IF = mem
   DE = max(decoder, reg_read) + alu
   MW = mem + reg_write

   sclock = IF + DE + MW
   pclock = max(IF, DE, MW)

   sthroughput = sclock * 100

   platency = pclock * 3
   pthroughput = pclock * (100 + 2)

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