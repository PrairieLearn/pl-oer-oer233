#include "cacheblock.h"

uint32_t Cache::Block::get_address() const {
  // TODO
  uint32_t address = 0;
  address |= _tag;
  address <<= _cache_config.get_num_index_bits();
  address |= _index;
  address <<= _cache_config.get_num_block_offset_bits();

  return address;
}
