import random 
import string
import math

def generate(data): 
   data["correct_answers"]["a1"] = 0
   data["correct_answers"]["a2"] = 0
   data["correct_answers"]["a3"] = 0
   data["correct_answers"]["a4"] = 1
   data["correct_answers"]["a5"] = 0
   data["correct_answers"]["a6"] = 0
   data["correct_answers"]["a7"] = 0
   data["correct_answers"]["a8"] = 0
   data["correct_answers"]["b1"] = 0
   data["correct_answers"]["b2"] = 1
   data["correct_answers"]["b3"] = 0
   data["correct_answers"]["b4"] = 0
   data["correct_answers"]["b5"] = 0
   data["correct_answers"]["b6"] = 0
   data["correct_answers"]["b7"] = 1
   data["correct_answers"]["b8"] = 0
   
   return data 