from cache_tables import generate_cache
import random

def generate(data):
    # generate_cache(data, answers_name, num_ways,
    #                 index_bits,
    #                 num_addr,
    #                 addr_bits = 5,
    #                 block_bits = 1)

    generate_cache(data, 'cache', set_bits=2, ways=2, num_addr=6, addr_bits=5, block_bits=1, base=random.choice(['hex','bin']))
