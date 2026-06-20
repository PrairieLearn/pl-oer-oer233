from cache_tables import generate_cache
import random

def generate(data):
    # generate_cache(data, answers_name, num_ways,
    #                 index_bits,
    #                 num_addr,
    #                 addr_bits = 5,
    #                 block_bits = 1)

    set_bits = random.randint(1,3)
    block_bits = random.randint(1,3)
    base = random.choice(['hex', 'bin'])
    if base == 'hex':
      tag_bits = random.randint(6,10)
      data['params']['tag_width'] = 100
    else:
      tag_bits = random.randint(1,4)
      data['params']['tag_width'] = 60
    addr_bits = block_bits + set_bits + tag_bits
    generate_cache(data, 'cache', 1, set_bits, 4,
                        addr_bits = addr_bits,
                        block_bits = block_bits,
                        min_hits = 1,
                        min_miss = 1,
                        base = base)
