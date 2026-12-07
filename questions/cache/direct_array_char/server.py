import random
from cache_tables import generate_cache

def generate(data): 
  # number of addresses to generate
  NUM_ADDR = 8
  addr_bits = 8
  set_bits = 2
  block_bits = 3

  address_list = []
  acc_addr = random.randint(2,2**(addr_bits-3) - 9) * 8 # make addr a multiple of 4 (i.e., offset 0)
  start_offset = random.randint(2,6)
  for x in range(NUM_ADDR):
    acc_off = start_offset + x

    address_list.append(acc_addr+acc_off)

  generate_cache(data, 'cache', ways=1, set_bits=set_bits, address_list=address_list,
                      addr_bits = addr_bits,
                      block_bits = block_bits,
                      empty_cache = True,
                      show_valid = True,
                      min_hits = 1,
                )

  data['params']['start_address'] = hex(acc_addr - 8)
  data['params']['array_pointer'] = hex(acc_addr + start_offset)
  del data['params']['mem_table'][acc_addr+24:]
  del data['params']['mem_table'][:acc_addr-8]

  data['params']['cache0'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2d7'], 'lru': ['0'], 'blocks': [['28', '139', '134', '194']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]

  data['correct_answers']['cache0'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2d7'], 'lru': ['0'], 'blocks': [['28', '139', '134', '194']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]

  data['params']['cache0f'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['91', '42', '55', '54']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]

  data['correct_answers']['cache0f'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['91', '42', '55', '54']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]

  data['params']['cache1'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2d7'], 'lru': ['0'], 'blocks': [['28', '139', '134', '194']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]

  data['correct_answers']['cache1'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2d7'], 'lru': ['0'], 'blocks': [['28', '139', '134', '194']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]


  data['params']['cache1f'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['91', '42', '55', '54']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]

  data['correct_answers']['cache1f'] = [
                  {'tags': ['0x590'], 'lru': ['0'], 'blocks': [['188', '133', '214', '47']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x0dd'], 'lru': ['0'], 'blocks': [['221', '12', '30', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['204', '216', '59', '229']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x2ef'], 'lru': ['0'], 'blocks': [['91', '42', '55', '54']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x3ac'], 'lru': ['0'], 'blocks': [['251', '224', '135', '95']], 'valid': ['1'], 'dirty': ['1']}, 
                  {'tags': ['0x192'], 'lru': ['0'], 'blocks': [['82', '133', '135', '131']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x200'], 'lru': ['0'], 'blocks': [['170', '199', '209', '237']], 'valid': ['1'], 'dirty': ['0']}, 
                  {'tags': ['0x1e4'], 'lru': ['0'], 'blocks': [['1', '57', '59', '49']], 'valid': ['1'], 'dirty': ['0']}]
