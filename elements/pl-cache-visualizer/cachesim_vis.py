# from numpy import uint32
import math

# Important Notes:
# 1. assertions were commented to improve performance
# 2. uint32 and numpy were got rid of, which leads to a huge performance boost but is not type-safe.
# If needed, uncomment all way_nums with uint32


# ─── UTILITIES ──────────────────────────────────────────────────────────────────
def is_power_of_2(num):
    return num != 0 and ((num & (num - 1)) == 0)


def log_2(num):
    # assert(is_power_of_2(num))
    return int(math.log(num, 2))
    # return uint32(math.log(num, 2))


def extract_tag(address, cache_config):
    index_bits = cache_config.get_num_index_bits()
    block_offset_bits = cache_config.get_num_block_offset_bits()
    ret = format(address, "b")
    ret = ret[:-(index_bits + block_offset_bits)]
    return int(ret, 2) if ret else 0


def extract_index(address, cache_config):
    index_bits = cache_config.get_num_index_bits()
    block_offset_bits = cache_config.get_num_block_offset_bits()
    ret = format(address, "b")
    ret = ret[-(index_bits + block_offset_bits):-block_offset_bits]
    return int(ret, 2) if ret else 0


def extract_block_offset(address, cache_config):
    block_offset_bits = cache_config.get_num_block_offset_bits()
    ret = format(address, "b")
    ret = ret[-block_offset_bits:]
    return int(ret, 2)
# ─── UTILITIES ──────────────────────────────────────────────────────────────────


class CacheConfig:
    def __init__(self, size, block_size, associativity, address_length=32):
        self.__size = size
        self.__block_size = block_size
        self.__associativity = associativity
        self.__num_address_bits = address_length
        # self.__size = uint32(size)
        # self.__block_size = uint32(block_size)
        # self.__associativity = uint32(associativity)
        # self.__num_address_bits = uint32(address_length)
        self.__num_block_offset_bits = log_2(block_size)
        self.__num_index_bits = log_2(size // associativity // block_size)
        # assert(self.__num_address_bits >=
        #       self.__num_block_offset_bits + self.__num_index_bits)
        self.__num_tag_bits = self.__num_address_bits - \
            self.__num_block_offset_bits - self.__num_index_bits
        # self.__num_tag_bits = uint32(
        #    self.__num_address_bits - self.__num_block_offset_bits - self.__num_index_bits)

    def get_size(self):
        return self.__size

    def get_block_size(self):
        return self.__block_size

    def get_associativity(self):
        return self.__associativity

    def get_num_block_offset_bits(self):
        return self.__num_block_offset_bits

    def get_num_index_bits(self):
        return self.__num_index_bits

    def get_num_tag_bits(self):
        return self.__num_tag_bits

    def get_num_address_bits(self):
        return self.__num_address_bits


class Cache:
    class Block:
        def __init__(self, index, cache_config):
            # there aren't actually stored in a cache block in real caches
            # we use them here for simplicity
            self.__index = index
            self.__last_used_time = 0

            self.__tag = 0
            self.__valid = False

            self.__cache_config = cache_config

            # used for testing purposes
            # self.__touches = Counter()
            # self.__reads = Counter()
            # self.__writes = Counter()

        def get_tag(self):
            # self.__touches.increment()
            return self.__tag

        def set_tag(self, tag):
            self.__tag = tag

        def is_valid(self):
            return self.__valid

        def mark_as_valid(self):
            self.__valid = True

        def get_last_used_time(self):
            return self.__last_used_time

        def set_last_used_time(self, time):
            self.__last_used_time = time

        def get_address(self):
            index_bits = self.__cache_config.get_num_index_bits()
            block_offset_bits = self.__cache_config.get_num_block_offset_bits()
            return ((self.__tag << index_bits) | self.__index) << block_offset_bits
            # return uint32(((self.__tag << index_bits) | self.__index) << block_offset_bits)

    def __init__(self, config):
        self.__config = config
        self.__blocks = list()
        self.__init_blocks()

    def get_blocks_in_set(self, index):
        # num_sets = self.__config.get_size(
        # ) // self.__config.get_block_size() // self.__config.get_associativity()
        # assert(index < num_sets)
        first_block = index * self.__config.get_associativity()
        last_block = first_block + self.__config.get_associativity()
        set_ = self.__blocks[first_block:last_block]
        return set_

    def get_config(self):
        return self.__config

    def __init_blocks(self):
        num_blocks = self.__config.get_size() // self.__config.get_block_size()
        # num_blocks = uint32(self.__config.get_size() // self.__config.get_block_size())

        for i in range(num_blocks):
            index = i // self.__config.get_associativity()
            # index = uint32(i // self.__config.get_associativity())
            block = self.Block(index, self.__config)
            self.__blocks.append(block)


class CacheSimulator:
    def __init__(self, cache):
        self.__cache = cache
        # cache initialized.
        self.__use_clock = 0
        self.__hits = 0

    def check_block_in_cache(self, address):
        index = extract_index(address, self.__cache.get_config())
        tag = extract_tag(address, self.__cache.get_config())
        blocks = self.__cache.get_blocks_in_set(index)
        for block in blocks:
            if (block.is_valid() and block.get_tag() == tag):
                return True
        return False

    def get_accesses(self):
        return self.__use_clock

    def access(self, address):
        # /**
        #  * 1. Use `find_block` to find the `block` caching `address`.
        #  * 2. If not found, use `bring_block_into_cache` cache `address` in `block`.
        #  * 3. Update the `last_used_time` for the `block`.
        #  * 4. Use `read_word_at_offset` to return the data at `address`.
        #  */
        self.__use_clock += 1
        isHit = True

        block, num = self.find_block(address)
        if (block == None):
            isHit = False
            block, num = self.bring_block_into_cache(address)
        block.set_last_used_time(self.__use_clock)

        return isHit, num

    def get_hits(self):
        return self.__hits

    def find_block(self, address):
        # /**
        #  * 1. Use `_cache->get_blocks_in_set` to get all the blocks that could
        #  *    possibly have `address` cached.
        #  * 2. Loop through all these blocks to see if any one of them actually has
        #  *    `address` cached (i.e. the block is valid and the tags match).
        #  * 3. If you find the block, increment `_hits` and return a pointer to the
        #  *    block. Otherwise, return NULL.
        #  */
        index = extract_index(address, self.__cache.get_config())
        tag = extract_tag(address, self.__cache.get_config())
        blocks = self.__cache.get_blocks_in_set(index)
        for num, block in enumerate(blocks):
            if block.get_tag() == tag and block.is_valid():
                self.__hits += 1
                return block, num
        return None, -1

    def get_least_recently_used(self, address):
        index = extract_index(address, self.__cache.get_config())
        blocks = self.__cache.get_blocks_in_set(index)
        last_used_time = blocks[0].get_last_used_time()
        num = -1
        for i, block in enumerate(blocks):
            if (block.get_last_used_time() <= last_used_time):
                num = i
                last_used_time = block.get_last_used_time()
        return num

    def bring_block_into_cache(self, address):
        # /**
        #  * 1. Use `_cache->get_blocks_in_set` to get all the blocks that could
        #  *    cache `address`.
        #  * 2. Loop through all these blocks to find an invalid `block`. If found,
        #  *    skip to step 4.
        #  * 3. Loop through all these blocks to find the least recently used `block`.
        #  *    If the block is dirty, write it back to memory.
        #  * 4. Update the `block`'s tag. Read data into it from memory. Mark it as
        #  *    valid. Mark it as clean. Return a pointer to the `block`.
        #  */
        index = extract_index(address, self.__cache.get_config())
        tag = extract_tag(address, self.__cache.get_config())
        block_to_write = None
        num = -1
        blocks = self.__cache.get_blocks_in_set(index)
        for i, block in enumerate(blocks):
            if (not block.is_valid()):
                num = i
                block_to_write = block

        if (block_to_write == None):
            last_used_time = blocks[0].get_last_used_time()
            for i, block in enumerate(blocks):
                if (block.get_last_used_time() <= last_used_time):
                    num = i
                    block_to_write = block
                    last_used_time = block.get_last_used_time()

        block_to_write.set_tag(tag)
        block_to_write.mark_as_valid()
        return block_to_write, num

