from cachesim.utility_functions import CacheConfig
from random import sample, choice, randint, shuffle
from math import log2
from fractions import Fraction
import re

SIZEOF = {'int' : 4, 'double' : 8, 'float' : 4, 'long long' : 8, 'short' : 2, 'char' : 1}

def generate(data):
####################################################################################
# CACHE CONFIGURATION
    # Associativity, ranged from 1way to 2way
    asso = 2**randint(0, 1)
    # Cache size, ranged from 128B to 512B
    size = 2**randint(7, 9)
    # Block size, ranged from 8B to 64B
    bsize = 2**randint(3, 6)
    # The number of digits of addresses in hexadecimal
    hexdigits = randint(6, 8)
    # Address length, ranged from 24bit to 32bit
    addrbits = 4 * hexdigits
####################################################################################
# GENERATE ADDRESSES
    # helper function to generates fixed-width binary strings with the given range
    def _random_bits_(numBits): return format(
        randint(0, (1 << numBits) - 1), '0%db' % numBits)

    # create the given cache configuration to help extract bits
    cache_config = CacheConfig(size, bsize, asso, addrbits)
    numIndexBits = cache_config.get_num_index_bits()
    numOffsetBits = cache_config.get_num_block_offset_bits()
    numTagBits = cache_config.get_num_tag_bits()
    # randomly generate index bits and offset bits as fixed-width binary strings
    indexBits = _random_bits_(numIndexBits)
    # offset
    offsetBits = '0' * numOffsetBits
    # tag
    tagBits = '0' * numTagBits
    rndAddr1 = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)

    # The beginning addresses for arrays
    # !! MODIFY THE VARIABLE NAMES IF CHANGING C CODE !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    addresses = {"A": rndAddr1}
####################################################################################
# C CODE
    # randomly choose a type
    type = choice(('int', 'double', 'float', 'long long', 'short', 'char'))
    # the given C code
    c_code = '''
#define SIZE 3360
%s A[SIZE], total = 0;
for (int i = 0 ; i < SIZE ; i += %s) {
    total += A[i];
}'''

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size
    data["params"]["asso"] = asso
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code"] = c_code % (type, 'STRIDE')
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]
####################################################################################
# PART A
    # STRIDE in C code
    STRIDE = randint(1, 8)
    data["params"]["stride0"] = STRIDE
    # get the correct answers for the miss rate in part (a)
    miss_rate = min(Fraction(STRIDE * SIZEOF[type], bsize), 1)
    fractions = ['1/2', '1/4', '1/8', '2', '4', '8']
    for i in tuple(fractions):
        if miss_rate * Fraction(i) > 1:
            fractions.remove(i)
    fractions = sample(fractions, 3)
    data["params"]["rate00"] = str(miss_rate)
    data["params"]["rate01"] = str(miss_rate * Fraction(fractions[0]))
    data["params"]["rate02"] = str(miss_rate * Fraction(fractions[1]))
    data["params"]["rate03"] = str(miss_rate * Fraction(fractions[2]))
####################################################################################
    return data
