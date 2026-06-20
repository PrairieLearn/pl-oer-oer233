import random 
import string
import math

def generate(data): 

#Generate component latencies for load latency
   inst_mem = random.randint(2,10)
   reg_read = random.randint(1,5)
   alu = random.randint(3,5)
   reg_write = random.randint(1,5)
   data_mem = random.randint(2,10)

   data["params"]["inst_mem0"] = inst_mem
   data["params"]["reg_read0"] = reg_read
   data["params"]["alu0"] = alu
   data["params"]["reg_write0"] = reg_write
   data["params"]["data_mem0"] = data_mem

   pc2adder = alu + alu
   pcbranch = inst_mem + alu
   pczero = inst_mem + reg_read + alu
   pclw = inst_mem + reg_read + alu + data_mem + reg_write

   sclock = max(pc2adder, pcbranch, pczero, pclw)

   s100 = sclock * 100
   sthroughput = round(1/sclock * 10**9)

   data["correct_answers"]["sclock0"] = sclock
   data["correct_answers"]["slatency0"] = sclock
   data["correct_answers"]["s1000"] = s100
   data["correct_answers"]["sthroughput0"] = sthroughput

#Generate component latencies for 2alu latency
   inst_mem = random.randint(5,7)
   reg_read = random.randint(1,3)
   alu = random.randint(20,30)
   reg_write = random.randint(1,2)
   data_mem = random.randint(5,7)

   data["params"]["inst_mem1"] = inst_mem
   data["params"]["reg_read1"] = reg_read
   data["params"]["alu1"] = alu
   data["params"]["reg_write1"] = reg_write
   data["params"]["data_mem1"] = data_mem

   pc2adder = alu + alu
   pcbranch = inst_mem + alu
   pczero = inst_mem + reg_read + alu
   pclw = inst_mem + reg_read + alu + data_mem + reg_write

   sclock = max(pc2adder, pcbranch, pczero, pclw)

   s100 = sclock * 100
   sthroughput = round(1/sclock * 10**9)

   data["correct_answers"]["sclock1"] = sclock
   data["correct_answers"]["slatency1"] = sclock
   data["correct_answers"]["s1001"] = s100
   data["correct_answers"]["sthroughput1"] = sthroughput

   return data 