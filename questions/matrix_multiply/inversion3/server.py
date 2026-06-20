import random 
import string
import math
from random import choice

def generate(data): 

  
  data['correct_answers']['ijk_total'] = math.ceil(1080**3 * 5 / 4)
  data['correct_answers']['kij_total'] = math.ceil(1080**3 / 2)
  data['correct_answers']['jki_total'] = math.ceil(1080**3 * 2)
  return data 
