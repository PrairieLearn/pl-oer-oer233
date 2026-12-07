import random
from cache_tables import generate_cache

def generate(data): 
  # number of addresses to generate
  NUM_ADDR = 8
  addr_bits = 8
  set_bits = 2
  block_bits = 3

  address_list = []
  acc_addr = random.randint(2,2**(addr_bits-3) - 17) * 8 # make addr a multiple of 4 (i.e., offset 0)
  start_offset = random.randint(1,3)*2
  for x in range(NUM_ADDR):
    acc_off = start_offset + 2*x

    address_list.append(acc_addr+acc_off)

  generate_cache(data, 'cache', ways=1, set_bits=set_bits, address_list=address_list,
                      addr_bits = addr_bits,
                      block_bits = block_bits,
                      empty_cache = True,
                      show_valid = True,
                      min_hits = 1,
                )

  data['params']['start_address'] = hex(acc_addr)
  data['params']['array_pointer'] = hex(acc_addr + start_offset)
  del data['params']['mem_table'][acc_addr+32:]
  del data['params']['mem_table'][:acc_addr]
