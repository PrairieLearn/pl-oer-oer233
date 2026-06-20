import random 
import string
import math

def generate(data): 

#Generate register values and display fixed-width hex values
   reg_file = [0,0,0,0]

   for ii in range(4):
      reg_file[ii] = random.randint(0x00,0x4f)
      data["params"]["R"+str(ii)] = "{0:#0{1}x}".format(reg_file[ii],4)

   MIN = random.randint(0x00,0x7f)
   data["params"]["MIN"] = "{0:#0{1}x}".format(MIN,4)

   data_in = random.randint(0x00,0x7f)
   data["params"]["input"] = "{0:#0{1}x}".format(data_in,4)


#Generate control signals
   prob = random.randint(0,4)
   if prob > 1:
      en_sel = 2
   else:
      en_sel = prob

   prob = random.randint(0,5)
   if prob > 0:
      wr_enable = 1
   else:
      wr_enable = prob

   data["params"]["en_sel"] = format(en_sel, '02b')
   data["params"]["wr_enable"] = wr_enable

   #Generate control signals
   IDX = random.randint(0,3)
   data["params"]["IDX"] = format(IDX, '02b')


#Generate solutions
#Check whether MIN register should update
   if en_sel == 1:
      MIN = reg_file[IDX]
   elif en_sel == 2:
      if MIN > reg_file[IDX]:
          MIN = reg_file[IDX]

#Check whether register file should update
   if wr_enable == 1:
      reg_file[IDX] = data_in


#  uncomment this for quick answer checking
#   for ii in range(4):
#      data["params"]["R"+str(ii)+"_final"] = "{0:#0{1}x}".format(reg_file[ii],4)
#   data["params"]["MIN_final"] = "{0:#0{1}x}".format(MIN,4)

   for ii in range(4):
      data["correct_answers"]["R"+str(ii)+"_final"] = "{0:#0{1}x}".format(reg_file[ii],4)
   data["correct_answers"]["MIN_final"] = "{0:#0{1}x}".format(MIN,4)

   return data 