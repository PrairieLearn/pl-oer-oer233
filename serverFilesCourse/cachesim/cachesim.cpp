// #pragma once

// usage: g++ -Ofast -DNDEBUG -g0 -Wall -shared -std=c++17 -fPIC `python3 -m pybind11 --includes` cachesim.cpp -o cachesim`python3-config --extension-suffix` -static-libstdc++

#include <cassert>
#include <cstdint>
#include <fstream>
#include <unordered_map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
#include <numeric>
#include <variant>

#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

using std::make_pair;
using std::uint32_t;
using std::vector;
using namespace std;
namespace py = pybind11;
using namespace py;

inline bool is_power_of_2(uint32_t num)
{
  return num != 0 && (num & (num - 1)) == 0;
}

inline uint32_t log_2(uint32_t num)
{
  // assert(is_power_of_2(num));
  return 31 - __builtin_clz(num);
}

class CacheConfig
{
public:
  CacheConfig(uint32_t size, uint32_t block_size, uint32_t associativity, uint32_t address_length = 32)
      : _size(size), _block_size(block_size), _associativity(associativity), _address_length(address_length)
  {
    /**
     * TODO
     * Compute and set `_num_block_offset_bits`, `_num_index_bits`,
     * `_num_tag_bits`.
     */
    _num_block_offset_bits = log_2(block_size);
    _num_index_bits = log_2(size / associativity / block_size);
    _num_tag_bits = _address_length - _num_block_offset_bits - _num_index_bits;
  }

  uint32_t get_size() const { return _size; }
  uint32_t get_block_size() const { return _block_size; }
  uint32_t get_associativity() const { return _associativity; }
  uint32_t get_address_length() const { return _address_length; }

  uint32_t get_num_block_offset_bits() const { return _num_block_offset_bits; }
  uint32_t get_num_index_bits() const { return _num_index_bits; }
  uint32_t get_num_tag_bits() const { return _num_tag_bits; }

private:
  uint32_t _size;
  uint32_t _block_size;
  uint32_t _associativity;
  uint32_t _address_length;

  uint32_t _num_block_offset_bits;
  uint32_t _num_index_bits;
  uint32_t _num_tag_bits;
};

uint32_t extract_tag(uint32_t address, const CacheConfig &cache_config)
{
  // TODO
  uint32_t &&tag_bits = cache_config.get_num_tag_bits();
  // uint32_t &&index_bits = cache_config.get_num_index_bits();
  // uint32_t &&block_offset_bits = cache_config.get_num_block_offset_bits();
  uint32_t &&address_bits = cache_config.get_address_length();
  uint32_t mask = (1ULL << tag_bits) - 1;
  // uint32_t ret = (address >> (index_bits + block_offset_bits)) & mask;
  uint32_t ret = (address >> (address_bits - tag_bits)) & mask;
  return ret;
}

uint32_t extract_index(uint32_t address, const CacheConfig &cache_config)
{
  // TODO
  uint32_t &&index_bits = cache_config.get_num_index_bits();
  uint32_t &&block_offset_bits = cache_config.get_num_block_offset_bits();
  uint32_t mask = (1ULL << index_bits) - 1;
  uint32_t ret = (address >> block_offset_bits) & mask;
  return ret;
}

uint32_t extract_block_offset(uint32_t address,
                              const CacheConfig &cache_config)
{
  // TODO
  uint32_t &&block_offset_bits = cache_config.get_num_block_offset_bits();
  uint32_t mask = (1ULL << block_offset_bits) - 1;
  uint32_t ret = address & mask;
  return ret;
}

class Counter
{
public:
  Counter &operator++()
  {
    _increment();
    return *this;
  } // prefix
  Counter operator++(int)
  { // postfix
    Counter temp(*this);
    _increment();
    return temp;
  }
  uint32_t get_count() const { return _count; }

private:
  uint32_t _count = 0;
  void _increment() { ++_count; }
};

class Cache
{
public:
  class Block
  {
  public:
    Block(uint32_t index, const CacheConfig &cache_config)
        : _index(index),
          _cache_config(cache_config)
    {
      // nothing to see here. move along.
    }

    uint32_t get_tag() const
    {
      // ++_touches;
      return _tag;
    }
    void set_tag(uint32_t tag) { _tag = tag; }

    bool is_valid() const { return _valid; }
    void mark_as_valid() { _valid = true; }

    uint32_t get_last_used_time() const { return _last_used_time; }
    void set_last_used_time(uint32_t time) { _last_used_time = time; }

    uint32_t get_address() const
    {
      // TODO
      uint32_t &&index_bits = _cache_config.get_num_index_bits();
      uint32_t &&block_offset_bits = _cache_config.get_num_block_offset_bits();
      return ((_tag << index_bits) | _index) << block_offset_bits;
    }

  private:
    // there aren't actually stored in a cache block in real caches
    // we use them here for simplicity
    uint32_t _index;
    uint32_t _last_used_time = 0;

    uint32_t _tag = 0;
    bool _valid = false;

    const CacheConfig &_cache_config;

    // // used for testing purposes
    // mutable Counter _touches;
    // mutable Counter _reads;
    // mutable Counter _writes;
  };

  Cache(const CacheConfig &config) : _config(config) { init_blocks(); }

  ~Cache()
  {
    for (auto block : _blocks)
    {
      delete block;
    }
  }

  vector<Block *> get_blocks_in_set(uint32_t index) const
  {
    // uint32_t num_sets = _config.get_size() / _config.get_block_size() /
    //                     _config.get_associativity();
    // assert(index < num_sets);

    auto first_block = _blocks.begin() + (index * _config.get_associativity());
    auto last_block = first_block + _config.get_associativity();
    vector<Block *> set(first_block, last_block);
    return set;
  }

  const CacheConfig &get_config() const { return _config; }

private:
  vector<Block *> _blocks;
  CacheConfig _config;

  void init_blocks()
  {
    uint32_t num_blocks = _config.get_size() / _config.get_block_size();

    for (uint32_t i = 0; i < num_blocks; ++i)
    {
      uint32_t index = i / _config.get_associativity();
      Block *block = new Block(index, _config);
      _blocks.push_back(block);
    }
  }
};

class CacheSimulator
{
public:
  CacheSimulator(Cache *cache)
      : _cache(cache)
  {
    // cache initialized.
  }

  uint64_t access(uint32_t address) const
  {
    /**
     * TODO
     *
     * 1. Use `find_block` to find the `block` caching `address`.
     * 2. If not found, use `bring_block_into_cache` cache `address` in `block`.
     * 3. Update the `last_used_time` for the `block`.
     * 4. Use `read_word_at_offset` to return the data at `address`.
     */
    _use_clock++;

    bool isFound = true;

    Cache::Block *block = find_block(address);
    if (block == nullptr){
      block = bring_block_into_cache(address);
      isFound = false;
    }
    block->set_last_used_time(_use_clock.get_count());

    return isFound;
  }

  uint32_t get_hits() const { return _hits.get_count(); }

  uint32_t get_accesses() const { return _use_clock.get_count(); }

  bool check_block_in_cache(uint32_t address) const
  {
    uint32_t index = extract_index(address, _cache->get_config());
    uint32_t tag = extract_tag(address, _cache->get_config());
    vector<Cache::Block *> &&blocks = _cache->get_blocks_in_set(index);
    for (auto &block : blocks)
    {
      if (block->is_valid() && block->get_tag() == tag)
      {
        return true;
      }
    }
    return false;
  }

private:
  Cache *_cache;
  mutable Counter _use_clock;
  mutable Counter _hits;

  Cache::Block *find_block(uint32_t address) const
  {
    /**
     * TODO
     *
     * 1. Use `_cache->get_blocks_in_set` to get all the blocks that could
     *    possibly have `address` cached.
     * 2. Loop through all these blocks to see if any one of them actually has
     *    `address` cached (i.e. the block is valid and the tags match).
     * 3. If you find the block, increment `_hits` and return a pointer to the
     *    block. Otherwise, return nullptr.
     */
    uint32_t index = extract_index(address, _cache->get_config());
    uint32_t tag = extract_tag(address, _cache->get_config());
    vector<Cache::Block *> &&blocks = _cache->get_blocks_in_set(index);
    for (auto &block : blocks)
    {
      if (block->is_valid() && block->get_tag() == tag)
      {
        _hits++;
        return block;
      }
    }
    return nullptr;
  }
  Cache::Block *bring_block_into_cache(uint32_t address) const
  {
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
    uint32_t index = extract_index(address, _cache->get_config());
    uint32_t tag = extract_tag(address, _cache->get_config());
    Cache::Block *block_to_write = nullptr;
    vector<Cache::Block *> &&blocks = _cache->get_blocks_in_set(index);
    for (auto &block : blocks)
    {
      if (!block->is_valid())
      {
        block_to_write = block;
      }
    }
    if (block_to_write == nullptr)
    {
      uint32_t last_used_time = blocks.front()->get_last_used_time();
      for (auto &block : blocks)
      {
        if (block->get_last_used_time() <= last_used_time)
        {
          block_to_write = block;
          last_used_time = block->get_last_used_time();
        }
      }
    }
    block_to_write->set_tag(tag);
    block_to_write->mark_as_valid();
    return block_to_write;
  }
};

PYBIND11_MODULE(cachesim, m) {
    m.def("log_2", &log_2);
    m.def("is_power_of_2", &is_power_of_2);
    m.def("extract_tag", &extract_tag);
    m.def("extract_index", &extract_index);
    m.def("extract_block_offset", &extract_block_offset);
    py::class_<CacheConfig>(m, "CacheConfig")
        .def(py::init<uint32_t, uint32_t, uint32_t, uint32_t>())
        .def("get_num_index_bits", &CacheConfig::get_num_index_bits)
        .def("get_num_block_offset_bits", &CacheConfig::get_num_block_offset_bits)
        .def("get_num_tag_bits", &CacheConfig::get_num_tag_bits);
    py::class_<Cache>(m, "Cache")
        .def(py::init<const CacheConfig &>());
    py::class_<CacheSimulator>(m, "CacheSimulator")
        .def(py::init<Cache *>())
        .def("access", &CacheSimulator::access)
        .def("get_accesses", &CacheSimulator::get_accesses)
        .def("get_hits", &CacheSimulator::get_hits)
        .def("check_block_in_cache", &CacheSimulator::check_block_in_cache);
}
