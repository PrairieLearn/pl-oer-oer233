from cache_tables import generate_cache
import random

def generate(data):
    # generate_cache(data, answers_name, num_ways,
    #                 index_bits,
    #                 num_addr,
    #                 addr_bits = 5,
    #                 block_bits = 1)

    set_bits = random.randint(1,2)
    block_bits = random.randint(1,3)
    addr_bits = block_bits + set_bits + random.randint(6,10)
    ways = 2
    generate_cache(data, 'cache', ways, set_bits, 1,
                        addr_bits = addr_bits,
                        block_bits = block_bits,
                  )
