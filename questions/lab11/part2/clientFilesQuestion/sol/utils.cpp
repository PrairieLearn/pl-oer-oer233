#include "utils.h"

uint32_t extract_tag(uint32_t address, const CacheConfig& cache_config) {
  // TODO
  return address >> (cache_config.get_num_block_offset_bits() +
      cache_config.get_num_index_bits());
}

uint32_t extract_index(uint32_t address, const CacheConfig& cache_config) {
  // TODO
  uint32_t index_mask = (1 << cache_config.get_num_index_bits()) - 1;
  uint32_t num_block_offset_bits = cache_config.get_num_block_offset_bits();
  return (address >> num_block_offset_bits) & index_mask;
}

uint32_t extract_block_offset(uint32_t address, const CacheConfig& cache_config) {
  // TODO
  uint32_t num_block_offset_bits = cache_config.get_num_block_offset_bits();
  uint32_t block_offset_mask = (1 << num_block_offset_bits) - 1;
  return address & block_offset_mask;
}
