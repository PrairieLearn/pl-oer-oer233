#include "cachesimulator.h"

Cache::Block* CacheSimulator::find_block(uint32_t address) const {
  /**
   * TODO
   *
   * 1. Use `_cache->get_blocks_in_set` to get all the blocks that could
   *    possibly have `address` cached.
   * 2. Loop through all these blocks to see if any one of them actually has
   *    `address` cached (i.e. the block is valid and the tags match).
   * 3. If you find the block, increment `_hits` and return a pointer to the
   *    block. Otherwise, return NULL.
   */
  auto tag = extract_tag(address, _cache->get_config());
  auto index = extract_index(address, _cache->get_config());

  auto blocks = _cache->get_blocks_in_set(index);
  for (auto const& block : blocks) {
    if (block->is_valid() && block->get_tag() == tag) {
      ++_hits;
      return block;
    }
  }

  return NULL;
}

Cache::Block* CacheSimulator::bring_block_into_cache(uint32_t address) const {
  /**
   * TODO
   *
   * 1. Use `_cache->get_blocks_in_set` to get all the blocks that could
   *    cache `address`.
   * 2. Loop through all these blocks to find an invalid `block`. If found,
   *    skip to step 4.
   * 3. Loop through all these blocks to find the least recently used `block`.
   *    If the block is dirty, write it back to memory.
   * 4. Update the `block`'s tag. Read data into it from memory. Mark it as
   *    valid. Mark it as clean. Return a pointer to the `block`.
   */
  auto tag = extract_tag(address, _cache->get_config());
  auto index = extract_index(address, _cache->get_config());

  auto blocks = _cache->get_blocks_in_set(index);

  decltype(blocks)::value_type invalid_block = NULL;
  auto least_recently_used_block = blocks[0];

  for (auto const& block : blocks) {
    if (!block->is_valid() && !invalid_block) {
      invalid_block = block;
      break;
    }

    if (
      block->get_last_used_time() <
      least_recently_used_block->get_last_used_time()
    ) {
      least_recently_used_block = block;
    }
  }

  auto block = invalid_block;

  if (!block) {
    block = least_recently_used_block;
    if (block->is_dirty()) {
      block->write_data_to_memory(_memory);
    }
  }

  block->set_tag(tag);
  block->read_data_from_memory(_memory);
  block->mark_as_valid();
  block->mark_as_clean();
  return block;
}

uint32_t CacheSimulator::read_access(uint32_t address) const {
  /**
   * TODO
   *
   * 1. Use `find_block` to find the `block` caching `address`.
   * 2. If not found, use `bring_block_into_cache` cache `address` in `block`.
   * 3. Update the `last_used_time` for the `block`.
   * 4. Use `read_word_at_offset` to return the data at `address`.
   */
  auto block = find_block(address);

  if (!block) {
    block = bring_block_into_cache(address);
  }

  block->set_last_used_time((++_use_clock).get_count());

  auto block_offset = extract_block_offset(address, _cache->get_config());
  return block->read_word_at_offset(block_offset);
}

void CacheSimulator::write_access(uint32_t address, uint32_t word) const {
  /**
   * TODO
   *
   * 1. Use `find_block` to find the `block` caching `address`.
   * 2. If not found
   *    a. If the policy is write allocate, use `bring_block_into_cache`.
   *    a. Otherwise, directly write the `word` to `address` in the memory
   *       using `_memory->write_word` and return.
   * 3. Update the `last_used_time` for the `block`.
   * 4. Use `write_word_at_offset` to to write `word` to `address`.
   * 5. a. If the policy is write back, mark `block` as dirty.
   *    b. Otherwise, write `word` to `address` in memory.
   */
  auto block = find_block(address);
  if (!block) {
    if (_policy.is_write_allocate()) {
      block = bring_block_into_cache(address);
    } else {
      _memory->write_word(address, word);
      return;
    }
  }

  block->set_last_used_time((++_use_clock).get_count());

  auto block_offset = extract_block_offset(address, _cache->get_config());
  block->write_word_at_offset(word, block_offset);

  if (_policy.is_write_back()) {
    block->mark_as_dirty();
  } else {
    _memory->write_word(address, word);
  }
}
