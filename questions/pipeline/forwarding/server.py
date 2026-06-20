import random
import string
import math
import numpy as np

def generate(data):
   question_dict = {"the MEM stage to the A input of the ALU":'A2',
                    "the MEM stage to the B input of the ALU":'B2', 
                    "the WB stage to the data input of the data memory":'C1',
                    "the WB stage to the A input of the ALU":'A1',
                    "the WB stage to the B input of the ALU":'B1'}

   question, answer = random.choice(list(question_dict.items()))

   for i in range(0, 3):
      str1 = "answer" + str(i)
      data["params"][str1] = "false"

   if answer == 'A2' or answer == 'A1':
      data["params"]["mux"] = "A"
      if answer == 'A1':
         data["params"]["answer1"] = "true"
      else:
         data["params"]["answer2"] = "true"
   elif answer == 'B2' or answer == 'B1':
      data["params"]["mux"] = "B"
      if answer == 'B1':
         data["params"]["answer1"] = "true"
      else:
         data["params"]["answer2"] = "true"
   else:
      data["params"]["mux"] = "C"
      data["params"]["answer1"] = "true"

   data["params"]["question"] = question

   return data
