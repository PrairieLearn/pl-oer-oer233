import random 
import string
import math

def generate(data): 
  page_size = random.randint(0,6)
  data['params']['page_size'] = 2**page_size

  choice = random.randint(0,1)
  if choice == 0:
    data['params']['choice'] = 'Virtual Page Number (VPN)'
    data['correct_answers']['ans'] = 32 - 10 - page_size
  else:
    data['params']['choice'] = 'offset'
    data['correct_answers']['ans'] = 10 + page_size


  return data