#pragma once
#include <cstdint>
#include <vector>
#include <queue>

using std::uint64_t;
using std::vector;
using std::queue;

typedef struct{
    uint64_t address;
    uint64_t fecthTime;
} prefetch_entry;

class CacheConfig
{
public:
    CacheConfig(uint64_t size, uint64_t block_size, uint64_t associativity, uint64_t address_length);
    uint64_t get_size() const;
    uint64_t get_block_size() const;
    uint64_t get_associativity() const;
    uint64_t get_address_length() const;
    uint64_t get_num_block_offset_bits() const;
    uint64_t get_num_index_bits() const;
    uint64_t get_num_tag_bits() const;

private:
    uint64_t _size;
    uint64_t _block_size;
    uint64_t _associativity;
    uint64_t _address_length;
    uint64_t _num_block_offset_bits;
    uint64_t _num_index_bits;
    uint64_t _num_tag_bits;
};

uint64_t extract_index(uint64_t address, const CacheConfig &cache_config);
uint64_t extract_block_offset(uint64_t address, const CacheConfig &cache_config);

class Counter
{
public:
    Counter& operator++();
    Counter operator++(int);
    uint64_t get_count() const;
    void reset();
private:
    uint64_t _count = 0;
    void _increment();
};

class Cache
{
public:
    class Block
    {
    public:
        Block(uint64_t index, const CacheConfig &cache_config);
        uint64_t get_tag() const;
        void set_tag(uint64_t tag);
        bool is_valid() const;
        void mark_as_valid();
        void mark_as_invalid();
        uint64_t get_last_used_time() const;
        void set_last_used_time(uint64_t time);
        uint64_t get_address() const;

    private:
        uint64_t _index;
        uint64_t _last_used_time = 0;
        uint64_t _tag = 0;
        bool _valid = false;
        const CacheConfig &_cache_config;
    };

    Cache(const CacheConfig &config);
    ~Cache();
    vector<Block *> get_blocks_in_set(uint64_t index) const;
    const CacheConfig &get_config() const;
    void clear_blocks();

private:
    vector<Block *> _blocks;
    CacheConfig _config;
    void init_blocks();
};

class CacheSimulator
{
public:
    CacheSimulator();
    ~CacheSimulator();
    void initialize(Cache *cache);
    void reset();
    bool access(uint64_t address);
    void prefetch(uint64_t address, uint64_t wait_time);
    uint64_t get_hits() const;
    uint64_t get_accesses() const;
    bool check_block_in_cache(uint64_t address) const;

private:
    Cache *_cache;
    queue<prefetch_entry *> prefetch_entries;
    mutable Counter _use_clock;
    mutable Counter _hits;
    Cache::Block *find_block(uint64_t address) const;
    Cache::Block *bring_block_into_cache(uint64_t address) const;
};
