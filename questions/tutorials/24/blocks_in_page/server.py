import random 
import string
import math

def generate(data): 
  v_addr = random.randint(5,6)
  page_size = random.randint(0,6) + 10
  cache_size = random.randint(2,4) + page_size - 10
  block_size = random.randint(5,7)
  data['params']['v_addr'] = 2**v_addr
  data['params']['page_size'] = page_size
  data['params']['cache_size'] = 2**cache_size
  data['params']['block_size'] = 2**block_size

  choice = random.randint(0,1)
  if choice == 0:
    data['params']['page_description'] = f'{page_size}-bit page offset'
  else:
    page_bytes = 2**(page_size-10)
    data['params']['page_description'] = f'{page_bytes}KB page'

  data['correct_answers']['ans'] = 2**(page_size - block_size)

  return data