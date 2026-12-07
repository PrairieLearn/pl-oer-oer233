import random 
import string
import math
from random import choice
from tutorial_caches import generate_caches

def generate(data):
  generate_caches(data)

  associativity = 2**random.randint(0,3)

  # set to 4 or 8 sets 
  index_bits = random.randint(2,10)   # 4- or 8- sets
  num_sets = 2**index_bits
  num_blocks = num_sets * associativity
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

  if associativity == 1:
    given_info = [f'Consider a {text_cache_size}, direct-mapped cache that has {num_sets} sets',
                f'Consider a {text_cache_size}, direct-mapped cache that has {block_size} bytes per cache block.',
                f'Consider a direct-mapped cache that has {num_sets} sets and {block_size} bytes per cache block']
  else:
    given_info = [f'Consider a {text_cache_size}, {associativity}-way set associative cache that has {num_sets} <strong>sets</strong>.',
                f'Consider a {text_cache_size}, {associativity}-way set associative that has {block_size} bytes per cache block.',
                f'Consider a {associativity}-way set associative cache that has {num_sets} <strong>sets</strong> and {block_size} bytes per cache block',
                f'Consider a {text_cache_size}, {associativity}-way set associative cache that has {num_blocks} <strong>blocks</strong>',
                f'Consider a {associativity}-way set associative cache that has {num_blocks} <strong>blocks</strong> and {block_size} bytes per cache block']

  data['params']['given'] = random.choice(given_info)

  data['correct_answers']['sets_and_blocks'] = num_sets * block_size
  data['correct_answers']['num_sets'] = num_sets
  data['correct_answers']['block_size'] = block_size
  data['correct_answers']['block_size2'] = block_size
  feedback = f'<p>Number of sets = {num_sets}</p><p>Bytes per block = {block_size}</p>'
  data['params']['feedback'] = feedback
