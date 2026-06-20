import random 
import string
import math
from random import choice

def generate(data): 
  data["correct_answers"]["zero0"] = '1'
  data["correct_answers"]["zero1"] = '0'
  data["correct_answers"]["zero2"] = '0'
  data["correct_answers"]["zero3"] = '0'

  data["correct_answers"]["overflow0"] = '0'
  data["correct_answers"]["overflow1"] = '1'
  data["correct_answers"]["overflow2"] = '0'
  data["correct_answers"]["overflow3"] = '0'
  data["correct_answers"]["overflow4"] = '0'
  data["correct_answers"]["overflow5"] = '0'
  data["correct_answers"]["overflow6"] = '1'
  data["correct_answers"]["overflow7"] = '0'

  return data 
