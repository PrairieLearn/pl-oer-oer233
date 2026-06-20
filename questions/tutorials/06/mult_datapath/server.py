import random 
import string
import math

def generate(data): 

#Generate register values and display fixed-width hex values
   regA = random.randint(0x00,0x7f)
   data["params"]["A"] = "{0:#0{1}x}".format(regA,4) #fixed-width hex as a string

   regB = random.randint(0x0,0xf)
   data["params"]["B"] = hex(regB)

   regP = random.randint(0x00,0x7f)
   data["params"]["P"] = "{0:#0{1}x}".format(regP,4)

   inX = random.randint(0x00,0xf)
   data["params"]["X"] = hex(inX)

   inY = random.randint(0x00,0xf)
   data["params"]["Y"] = hex(inY)


#Generate control signals
#0 is LA, 1 is SA, 2 is LB, 3 is SB, 4 is LP, 5 is OP
   controls = [0,0,0,0,0,0]
   while sum(controls) < 2:
      for ii in range(6):
         controls[ii] = random.randint(0,1)
         data["params"]["controls"+str(ii)] = controls[ii]

#Generate solutions
#Check whether state of A should update
   if controls[0] == 0:
      regA_final = regA
   elif controls[1] == 0:
      regA_final = inX
   else:
      regA_final = regA << 1

#Check whether state of B should update
   if controls[2] == 0:
      regB_final = regB
   elif controls[3] == 0:
      regB_final = inY
   else:
      regB_final = regB >> 1

#Check whether state of P should update
   if controls[4] == 0:
      regP_final = regP
   elif controls[5] == 0:
      regP_final = 0
   else:
      regP_final = regP + regA

#  uncomment this for quick answer checking
#  data["params"]["A_final"] = hex(regA_final)
#  data["params"]["B_final"] = hex(regB_final)
#  data["params"]["P_final"] = hex(regP_final)

   data["correct_answers"]["A_final"] = "{0:#0{1}x}".format(regA_final,4)
   data["correct_answers"]["B_final"] = str(hex(regB_final))
   data["correct_answers"]["P_final"] = "{0:#0{1}x}".format(regP_final,4)

   return data 