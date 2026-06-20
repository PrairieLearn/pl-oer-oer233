#ifndef SIMPLECACHEBLOCK_H
#define SIMPLECACHEBLOCK_H

#include <vector>
#include <map>

class SimpleCacheBlock {
  char _data[4]; // assuming fixed cache block size of 4 Bytes
  bool _valid; // valid bit for a cache block
  int _tag; // tag for a cache block

  // Store new data and tag in a cache block
  void initialize(int tag, char data[]) {
    _tag = tag;
    for (int i = 0; i < 4; i++) {
      _data[i] = data[i];
    }
  }

 public:
  // Initialize cache block to be invalid
  SimpleCacheBlock() {
    _valid = false;
  }

  // Replace a cache block by setting valid bit to true and storing new data and tag
  void replace(int tag, char data[]) {
    _valid = true;
    initialize(tag, data);
  }

  // Get one byte of data from a cache block based on the offset
  char get_byte(int block_offset) {
    return _data[block_offset];
  }

  // Return the valid bit of a cache block
  bool valid() {
    return _valid;
  }

  // Return the current tag stored in a cache block
  int tag() {
    return _tag;
  }
};

class SimpleCache {
  // Create a vector of cache blocks for each set index, with the number of elements in the vector determined by the set associativity.
  std::map< int, std::vector< SimpleCacheBlock > > _cache;
  size_t _associativity;

 public:
  SimpleCache(int associativity, int index_range) {
    _associativity = associativity;
    for (int index = 0; index < index_range; index++) {
      _cache[index].resize(_associativity);
    }
  }

  // finish in simplecache.cpp
  int find(int tag, int index, int block_offset); 
  void insert(int tag, int index, char data[]);
};

#endif //SIMPLECACHEBLOCK_H
