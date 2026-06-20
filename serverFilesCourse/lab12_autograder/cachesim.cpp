#include "cachesim.h"
#include <cstdint>
#include <fstream>
#include <unordered_map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
#include <queue>
#include <numeric>

using std::make_pair;
using std::uint64_t;
using std::vector;
using std::queue;

inline bool is_power_of_2(uint64_t num)
{
    return num != 0 && (num & (num - 1)) == 0;
}

inline uint64_t log_2(uint64_t num)
{
    return 31 - __builtin_clz(num);
}

CacheConfig::CacheConfig(uint64_t size, uint64_t block_size, uint64_t associativity, uint64_t address_length)
: _size(size), _block_size(block_size), _associativity(associativity), _address_length(address_length){
    _num_block_offset_bits = log_2(block_size);
    _num_index_bits = log_2(size / associativity / block_size);
    _num_tag_bits = _address_length - _num_block_offset_bits - _num_index_bits;
}

uint64_t CacheConfig::get_size() const { return _size; }
uint64_t CacheConfig::get_block_size() const { return _block_size; }
uint64_t CacheConfig::get_associativity() const { return _associativity; }
uint64_t CacheConfig::get_address_length() const { return _address_length; }
uint64_t CacheConfig::get_num_block_offset_bits() const { return _num_block_offset_bits; }
uint64_t CacheConfig::get_num_index_bits() const { return _num_index_bits; }
uint64_t CacheConfig::get_num_tag_bits() const { return _num_tag_bits; }

uint64_t extract_tag(uint64_t address, const CacheConfig &cache_config){
    uint64_t &&tag_bits = cache_config.get_num_tag_bits();
    uint64_t &&address_bits = cache_config.get_address_length();
    uint64_t mask = (1ULL << tag_bits) - 1;
    uint64_t ret = (address >> (address_bits - tag_bits)) & mask;
    return ret;
}

uint64_t extract_index(uint64_t address, const CacheConfig &cache_config)
{
    uint64_t &&index_bits = cache_config.get_num_index_bits();
    uint64_t &&block_offset_bits = cache_config.get_num_block_offset_bits();
    uint64_t mask = (1ULL << index_bits) - 1;
    uint64_t ret = (address >> block_offset_bits) & mask;
    return ret;
}

uint64_t extract_block_offset(uint64_t address, const CacheConfig &cache_config)
{
    uint64_t &&block_offset_bits = cache_config.get_num_block_offset_bits();
    uint64_t mask = (1ULL << block_offset_bits) - 1;
    uint64_t ret = address & mask;
    return ret;
}

Counter& Counter::operator++(){
    _increment();
    return *this;
}
Counter Counter::operator++(int){
    Counter temp(*this);
    _increment();
    return temp;
}
uint64_t Counter::get_count() const { return _count; }
void Counter::reset(){ _count = 0; }
void Counter::_increment() { ++_count; }

Cache::Block::Block(uint64_t index, const CacheConfig &cache_config)
: _index(index),
_cache_config(cache_config)
{
    // nothing to see here. move along.
}

uint64_t Cache::Block::get_tag() const{
    return _tag;
}
void Cache::Block::set_tag(uint64_t tag) { _tag = tag; }
bool Cache::Block::is_valid() const { return _valid; }
void Cache::Block::mark_as_valid() { _valid = true; }
void Cache::Block::mark_as_invalid() { _valid = false; }
uint64_t Cache::Block::get_last_used_time() const { return _last_used_time; }
void Cache::Block::set_last_used_time(uint64_t time) { _last_used_time = time; }
uint64_t Cache::Block::get_address() const
{

    uint64_t &&index_bits = _cache_config.get_num_index_bits();
    uint64_t &&block_offset_bits = _cache_config.get_num_block_offset_bits();
    return ((_tag << index_bits) | _index) << block_offset_bits;
}

Cache::Cache(const CacheConfig &config) : _config(config) { init_blocks(); }
Cache::~Cache(){
    for (auto block : _blocks)
    {
        delete block;
    }
}
vector<Cache::Block *> Cache::get_blocks_in_set(uint64_t index) const {
    auto first_block = _blocks.begin() + (index * _config.get_associativity());
    auto last_block = first_block + _config.get_associativity();
    vector<Block *> set(first_block, last_block);
    return set;
}

const CacheConfig & Cache::get_config() const { return _config; }
void Cache::clear_blocks()
{
    for (auto &block : _blocks)
    {
        block->mark_as_invalid();
    }
}

void Cache::init_blocks()
{
    uint64_t num_blocks = _config.get_size() / _config.get_block_size();

    for (uint64_t i = 0; i < num_blocks; ++i)
    {
        uint64_t index = i / _config.get_associativity();
        Block *block = new Block(index, _config);
        _blocks.push_back(block);
    }
}

CacheSimulator::CacheSimulator(){}
CacheSimulator::~CacheSimulator(){
    while (!prefetch_entries.empty()){
        delete prefetch_entries.front();
        prefetch_entries.pop();
    }
}

void CacheSimulator::initialize(Cache *cache){
    _cache = cache;
}

void CacheSimulator::reset()
{
    _use_clock.reset();
    _hits.reset();
    _cache->clear_blocks();
    while (!prefetch_entries.empty()){
        delete prefetch_entries.front();
        prefetch_entries.pop();
    }
}

bool CacheSimulator::access(uint64_t address)
{
    if (prefetch_entries.size() != 0){
        prefetch_entry * entry = prefetch_entries.front();
        while (entry->fecthTime == _use_clock.get_count()) {
            if (!check_block_in_cache(entry->address)){
                Cache::Block *block = bring_block_into_cache(entry->address);
                block->set_last_used_time(_use_clock.get_count());
            }
            prefetch_entries.pop();
            if (prefetch_entries.size() == 0){
                break;
            }
            entry = prefetch_entries.front();
        }
    }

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

void CacheSimulator::prefetch(uint64_t address, uint64_t wait_time) {
    prefetch_entry * entry = new prefetch_entry;
    entry->address = address;
    entry->fecthTime = _use_clock.get_count() + wait_time;
    prefetch_entries.push(entry);
}

uint64_t CacheSimulator::get_hits() const { return _hits.get_count(); }

uint64_t CacheSimulator::get_accesses() const { return _use_clock.get_count(); }

bool CacheSimulator::check_block_in_cache(uint64_t address) const
{
    uint64_t index = extract_index(address, _cache->get_config());
    uint64_t tag = extract_tag(address, _cache->get_config());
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

Cache::Block * CacheSimulator::find_block(uint64_t address) const
{
    uint64_t index = extract_index(address, _cache->get_config());
    uint64_t tag = extract_tag(address, _cache->get_config());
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

Cache::Block * CacheSimulator::bring_block_into_cache(uint64_t address) const
{
    uint64_t index = extract_index(address, _cache->get_config());
    uint64_t tag = extract_tag(address, _cache->get_config());
    Cache::Block *block_to_write = nullptr;
    vector<Cache::Block *> &&blocks = _cache->get_blocks_in_set(index);
    for (auto &block : blocks)
    {
        if (!block->is_valid())
        {
            block_to_write = block;
            break;
        }
    }
    if (block_to_write == nullptr)
    {
        uint64_t last_used_time = blocks.front()->get_last_used_time();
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
