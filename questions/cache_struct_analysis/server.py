from cachesim.utility_functions import getTypeSize, scoreAccessesAndMissesPart, scoreAddressSequence, CacheConfig
from random import sample, randint, seed
from math import log2, sqrt, floor
import re

def generate(data):
    generator_seed = randint(0,10000000)
    data['params']['generator_seed'] = generator_seed
    seed(generator_seed)
    # Code for display only
    data['params']['q1'] = open('q1.cpp').read()

    # Cache Configuration: Data is small so cache can be big
    bsize = 32
    asso = 1
    size = 16*1024
    addrbits = 32
    hexdigits = addrbits / 4

    data['params']['bsize'] = bsize
    data['params']['asso'] = asso
    data['params']['addressbits'] = addrbits
    if asso == 1:
        data['params']['assoName'] = 'direct-mapped'
    else:
        data['params']['assoName'] = '$' + str(asso) + '$-way set associative'
    data['params']['size'] = size
    if size >= 1024:
        data['params']['sizeName'] = str(size//1024) + 'KB'
    else:
        data['params']['sizeName'] = str(size) + 'B'

    def _random_bits_(numBits): return format(
        randint(0, (1 << numBits) - 1), '0%db' % numBits)

    # create the given cache configuration to help extract bits
    cache_config = CacheConfig(size, bsize, asso, addrbits)
    numIndexBits = cache_config.get_num_index_bits()
    numOffsetBits = cache_config.get_num_block_offset_bits()
    numTagBits = cache_config.get_num_tag_bits()

    indexBits = '0' * numIndexBits
    offsetBits = '0' * numOffsetBits
    tagBits = _random_bits_(numTagBits)
    rndAddr1 = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)

    index2 = bin(100).replace("0b", "")
    index2 = '0' * (numIndexBits - len(index2)) + index2
    rndAddr2 = tagBits + index2 + offsetBits
    rndAddr2 = '0x' + format(int(rndAddr2, 2), '0%dX' % hexdigits)

    addresses = {"things": rndAddr1, "how_heavy_are_things_this_color": rndAddr2}

    data['params']['thingsAddress'] = rndAddr1
    data['params']['heavyAddress'] = rndAddr2

    tagBits = bin(int(tagBits, 2) + 1).replace("0b", "")
    tagBits = '0' * (numTagBits - len(tagBits)) + tagBits
    index2 = bin(25).replace("0b", "")
    index2 = '0' * (numIndexBits - len(index2)) + index2
    rndAddr2 = tagBits + index2 + offsetBits
    rndAddr2 = '0x' + format(int(rndAddr2, 2), '0%dX' % hexdigits)
    data['params']['heavyAddress_2'] = rndAddr2

# Part A : Addresses when if is false:
    c_code = '''
struct thing {
    char id[4];
    int size;
    int color;
    int weight;
};

enum colors {RED, BLUE, GREEN, YELLOW, NUM_COLORS};
struct thing things[100];   // filled somewhere else

int how_heavy_are_things_this_color[NUM_COLORS] = {0};

for (int color = 0 ; color < NUM_COLORS ; color ++) {
    for (int i = 0 ; i < 100 ; i ++) {
        things[i].color;
    }
}

'''

    # analyser = Analyser(size, bsize, asso, addrbits)
    # varList = analyser.runcode(c_code, addresses)
    # answer = analyser.get_log()

    # for i in range(6):
        # data["correct_answers"]["addra" + str(i)] = format(answer[i]['address'], '0%dX' % hexdigits)
        # data["params"]["hita" + str(i)] = "true" if answer[i]['hit'] else "false"
        # data["params"]["missa" + str(i)] = "false" if answer[i]['hit'] else "true"

# Part B : Addresses when if is true:
    c_code = '''
struct thing {
    char id[4];
    int size;
    int color;
    int weight;
};

enum colors {RED, BLUE, GREEN, YELLOW, NUM_COLORS};
struct thing things[100];   // filled somewhere else

int how_heavy_are_things_this_color[NUM_COLORS] = {0};

for (int color = 0 ; color < NUM_COLORS ; color ++) {
    for (int i = 0 ; i < 100 ; i ++) {
        things[i].color;
        how_heavy_are_things_this_color[color];
        things[i].weight;
        how_heavy_are_things_this_color[color];
    }
}

'''
    # analyser.reset()
    # varList = analyser.runcode(c_code, addresses)
    # answer = analyser.get_log()

    # for i in range(6):
        # data["correct_answers"]["addrb" + str(i)] = format(answer[i]['address'], '0%dX' % hexdigits)
        # data["params"]["hitb" + str(i)] = "true" if answer[i]['hit'] else "false"
        # data["params"]["missb" + str(i)] = "false" if answer[i]['hit'] else "true"

    # data["correct_answers"]["num_misses"] = analyser.get_num_misses()
    # data["correct_answers"]["num_misses_prefetch"] = 3
    # data["correct_answers"]["num_misses_loop_2"] = 50 + 100 + 50 * 1 / 512

#def grade(data):
