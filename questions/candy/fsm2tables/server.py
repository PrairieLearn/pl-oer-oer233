import random 
import string
import math
from random import choice

def generate(data): 
  data["correct_answers"]["outA"] = '0'
  data["correct_answers"]["outB"] = '0'
  data["correct_answers"]["outC"] = '0'
  data["correct_answers"]["outD"] = '1'
  data["correct_answers"]["outE"] = '1'

  data["correct_answers"]["A00"] = 'A'
  data["correct_answers"]["A01"] = 'B'
  data["correct_answers"]["A10"] = 'C'
  data["correct_answers"]["B00"] = 'B'
  data["correct_answers"]["B01"] = 'C'
  data["correct_answers"]["B10"] = 'D'
  data["correct_answers"]["C00"] = 'C'
  data["correct_answers"]["C01"] = 'D'
  data["correct_answers"]["C10"] = 'E'
  data["correct_answers"]["D00"] = 'A'
  data["correct_answers"]["D01"] = 'B'
  data["correct_answers"]["D10"] = 'C'
  data["correct_answers"]["E00"] = 'B'
  data["correct_answers"]["E01"] = 'C'
  data["correct_answers"]["E10"] = 'D'

  return data 
