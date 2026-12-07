import random 
import string
import math
from tutorial_caches import generate_caches 
from random import choice

def generate(data): 
  generate_caches(data)
  associativity = 1

  # set to 4 or 8 sets 
  index_bits = random.randint(2,10)   # 4- or 8- sets
  num_sets = 2**index_bits
  data['params']['num_sets'] = num_sets

  # Pick block size to make offset and index strip full hex digits
  offset_bits = random.randint(1,6) 
  block_size = 2**offset_bits

  data['params']['block_size'] = block_size

  cache_size = num_sets * block_size * associativity
  if cache_size > 1024:
    text_cache_size = f'{cache_size//1024}KB (K = 2<sup>10</sup>)'
  else:
    text_cache_size = f'{cache_size}B'

  given_info = [f'Consider a {text_cache_size}, direct-mapped cache that has {num_sets} blocks',
              f'Consider a {text_cache_size}, direct-mapped cache that has {block_size} bytes per cache block.',
              f'Consider a direct-mapped cache that has {num_sets} blocks and {block_size} bytes per cache block',
              f'Consider a direct-mapped cache that has {block_size} bytes per cache block and {num_sets} blocks ']

  data['params']['given'] = random.choice(given_info)

  data['correct_answers']['sets_and_blocks'] = num_sets * block_size
  data['correct_answers']['num_sets'] = num_sets
  data['correct_answers']['block_size'] = block_size
  data['correct_answers']['block_size2'] = block_size
  feedback = f'<p>Number of blocks = {num_sets}</p><p>Bytes per block = {block_size}</p>'

  data['params']['feedback'] = feedback
