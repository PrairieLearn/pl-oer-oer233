from cache_tables import generate_cache

def generate(data):

  # generate_cache(data, num_ways, index_bits, num_addr)
  
  generate_cache(data, 'cache', 4, 0, 6, addr_bits = 4)

  return data
