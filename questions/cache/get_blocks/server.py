import random
import math

def generate(data):

  block_size_exp = random.randint(3,6)
  block_size = 2**block_size_exp
  data["params"]["block_size"] = block_size

  cache_size_exp = random.randint(8,12)
  cache_size = 2**cache_size_exp
  data["params"]["cache_size"] = cache_size

  array_size = random.randint(200,250)
  data["params"]["array_size"] = array_size

  type_choice = random.randint(0, 1)
  if type_choice == 0:
    data["params"]["data_type"] = "integer"
    array_bytes = array_size * 4
  else:
    data["params"]["data_type"] = "character"
    array_bytes = array_size

  prompt_choice = random.randint(0,1)
  if prompt_choice == 0:
    data["params"]["transfer_type"] = "blocks of data will be transferred between data memory and the cache "
    data["correct_answers"]["transfers"] = math.ceil(array_bytes / block_size)
    data["params"]["feedback"] = f'We transfer data from data memory to the cache in blocks. Our array spans {array_bytes}/{block_size} cache blocks (remember to round up).'
  else:
    data["params"]["transfer_type"] = "times will data be transferred between the cache and the register file "
    data["correct_answers"]["transfers"] = array_size
    data["params"]["feedback"] = f'We transfer data from cache to the register file one element of the array at a time (e.g., using a <code>lw</code> or <code>lb</code> instruction).'
