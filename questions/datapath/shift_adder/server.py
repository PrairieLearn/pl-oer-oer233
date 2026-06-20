import random 
import string
import math

def generate(data): 

#Generate register values and display fixed-width hex values
   regC = random.randint(0x1,0xf)
   data["params"]["C"] = "{0:#0{1}x}".format(regC,3) #fixed-width hex as a string

   inX = random.randint(0x0,0xf)
   data["params"]["X"] = hex(inX)

#Generate control signals
#0 is LA, 1 is SA, 2 is LB, 3 is SB, 4 is LP, 5 is OP
   prob = random.randint(0,5)
   if prob == 0:
      LC = 0
   else:
      LC = 1
   data["params"]["LC"] = LC

   S_bin = random.randint(0,3)
#   data["params"]["S"] = str(bin(S)).zfill(2)
   if S_bin == 0:
      S = "00"
   elif S_bin == 1:
      S = "01"
   elif S_bin == 2:
      S = "10"
   else:
      S = "11"
   data["params"]["S"] = S

   
#Generate solutions
#Check whether state of C should update
   if LC == 0:
      regC_final = regC
   elif S_bin == 0:
      regC_final = (regC + 1) & 0xf
   elif S_bin == 1:
      regC_final = inX
   elif S_bin == 2:
      regC_final = (regC << 1) & 0xf
   else:
      regC_final = regC >> 1

#  uncomment this for quick answer checking
#  data["params"]["C_final"] = hex(regC_final)

   data["correct_answers"]["C_final"] = "{0:#0{1}x}".format(regC_final,3)

   return data 