import random 
import string
import math

def generate(data): 
  v_addr = random.randint(32,45)
  page_size = random.randint(0,6) + 10
  ppn_size = v_addr - page_size - random.randint(0,3)
  if ppn_size > 32:
      ppn_size = 32
  cache_size = random.randint(2,4) + page_size - 10
  block_size = random.randint(5,7)
  data['params']['v_addr'] = v_addr
  data['params']['ppn_size'] = ppn_size
  data['params']['page_size'] = page_size
  data['params']['ppn_size'] = ppn_size
  data['params']['cache_size'] = 2**cache_size
  data['params']['block_size'] = 2**block_size

  choice = random.randint(0,1)
  if choice == 0:
    data['params']['page_description'] = f'{page_size}-bit page offset'
  else:
    page_bytes = 2**(page_size-10)
    data['params']['page_description'] = f'{page_bytes}KB page'

  page_table_size_bits = v_addr - page_size + 2

  if page_table_size_bits >= 30:
    page_table_size = 2**(page_table_size_bits - 30)
    data['params']['units'] = 'GB'
  elif page_table_size_bits >= 20:
    page_table_size = 2**(page_table_size_bits - 20)
    data['params']['units'] = 'MB'
  elif page_table_size_bits >= 10:
    page_table_size = 2**(page_table_size_bits - 10)
    data['params']['units'] = 'KB'
  else:
    page_table_size = 2**(page_table_size_bits)
    data['params']['units'] = 'B'


  data['correct_answers']['ans'] = page_table_size
  return data