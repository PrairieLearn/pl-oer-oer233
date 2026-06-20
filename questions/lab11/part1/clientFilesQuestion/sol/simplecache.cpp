#include "simplecache.h"

int SimpleCache::find(int tag, int index, int block_offset) {
  // find the right set based on the index
  auto set = _cache[index];

  // find the right valid block based on tag
  for (auto& block : set) {
    if (block.tag() == tag && block.valid()) {
      // find the right byte based on block_offset
      return block.get_byte(block_offset);
    }
  }

  return 0xdeadbeef;
}

void SimpleCache::insert(int tag, int index, char data[]) {
  // find the right set based on the index
  auto& set = _cache[index];

  SimpleCacheBlock* insertion_block = &set[0];
  for (auto& block : set) {
    // find first invalid block
    if (not block.valid()) {
      insertion_block = &block;
      break;
    }
  }

  insertion_block->replace(tag, data);
}
