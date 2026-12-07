from cache_tables import generate_cache
from tutorial_caches import generate_caches 

def generate(data):
  generate_caches(data)

  # generate_cache(data, num_ways, index_bits, num_addr)
  
  generate_cache(data, 'cache', 3, 0, 1, addr_bits = 4)

  return data
