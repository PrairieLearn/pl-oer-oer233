import random
import math

def generate(data):

  # Generate cache parameters
  total_size_KB =  3# random.randint(2,6)
  block_size = 5 # random.randint(4,6)

  data['params']['cache_size'] = 2**total_size_KB
  data['params']['block_size'] = 2**block_size

  # direct-mapped
  index_size1 = 10 + total_size_KB - block_size
  tag_size1 = 32 - block_size - index_size1

  data['correct_answers']['sets_and_blocks1'] = 2**(index_size1 + block_size)
  data['correct_answers']['num_sets1'] = 2**index_size1
  data['correct_answers']['blocks1'] = 2**block_size
  data['correct_answers']['blocks11'] = 2**block_size

  # 2-way
  index_size2 = 10 + total_size_KB - block_size - 1
  tag_size2 = 32 - block_size - index_size2

  data['correct_answers']['sets_and_blocks2'] = 2**(index_size2 + block_size)
  data['correct_answers']['num_sets2'] = 2**index_size2
  data['correct_answers']['blocks2'] = 2**block_size
  data['correct_answers']['blocks21'] = 2**block_size

  # 8-way
  index_size8 = 10 + total_size_KB - block_size - 3
  tag_size8 = 32 - block_size - index_size8

  data['correct_answers']['sets_and_blocks8'] = 2**(index_size8 + block_size)
  data['correct_answers']['num_sets8'] = 2**index_size8
  data['correct_answers']['blocks8'] = 2**block_size
  data['correct_answers']['blocks81'] = 2**block_size

  return data
