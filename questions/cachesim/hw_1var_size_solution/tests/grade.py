from analyser import Analyser, ArrayWrapper
from cachesim import CacheConfig, extract_index, extract_block_offset, extract_tag
from random import sample, choice, randint, shuffle, seed
from math import log2, ceil
from fractions import Fraction
from utility_functions import scoreAccessesAndMissesPart_5_percent_tolerance
import re

SIZEOF = {'int' : 4, 'double' : 8, 'float' : 4, 'long long' : 8, 'short' : 2, 'char' : 1}

def generate(data):
    generator_seed = data['params']['generator_seed']
    seed(generator_seed)
####################################################################################
# CACHE CONFIGURATION
    # Associativity, ranged from 1way to 2way
    # Removing 2-way set associative until it can be fixed because it appears to be buggy
    asso = 2**randint(0, 1)
    # Cache size, ranged from 64B to 256B
    size = 2**randint(6, 8)
    # Block size, ranged from 8B to 32B
    bsize = 2**randint(3, 5)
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
#define N 1000
%s A[%s], total = 0;
for (int j = 0 ; j < N ; j ++) {
    for (int i = 0 ; i < %s ; i ++) {
        total += A[i];
    }
}'''

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size
    data["params"]["asso"] = asso
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code"] = c_code % (type, 'SIZE', 'SIZE')
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]
####################################################################################
# PREPARATION
    # print(size)
    MINSIZE = size // SIZEOF[type] // 4    # Quater of cache size
    MAXSIZE = size // SIZEOF[type] // 2    # Half of cache size
    SIZES = [choice(range(max(MINSIZE-2, 1), MINSIZE)),
             choice(range(MAXSIZE, MAXSIZE+3)),
             choice(range(MINSIZE, MAXSIZE))]
    # print(type, MINSIZE, MAXSIZE)
    # print(SIZES)
    shuffle(SIZES)
####################################################################################
# PART A
    # SIZE in C code
    SIZE = 4*SIZES[0]    # just fitting in the cache
    data["params"]["size0"] = SIZE
    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    analyser.runcode(c_code % (type, SIZE, SIZE) , addresses)
    accesses = analyser.get_num_accesses()
    misses = analyser.get_num_misses()
    miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
    data['correct_answers']['parta'] = miss_rate
    # get the correct answers for the miss rate in part (a)
    # miss_rate = analyser.get_approximate_miss_rate(None, SIZE)
    # fractions = ['0', '1/2', '1/4', '1/8', '2', '4', '8']
    # for i in tuple(fractions):
    #     if miss_rate * Fraction(i) > 1:
    #         fractions.remove(i)
    # fractions = sample(fractions, 3)
    # fractions0 = sample(('1', '1/2', '1/4', '1/8', '1/16', '1/32'), 3)
    # data["params"]["rate00"] = str(miss_rate)
    # data["params"]["rate01"] = str(miss_rate * Fraction(fractions[0])) if miss_rate != 0 else fractions0[0]
    # data["params"]["rate02"] = str(miss_rate * Fraction(fractions[1])) if miss_rate != 0 else fractions0[1]
    # data["params"]["rate03"] = str(miss_rate * Fraction(fractions[2])) if miss_rate != 0 else fractions0[2]
####################################################################################
# PART B
    # SIZE in C code
    SIZE = 4*SIZES[1]
    data["params"]["size1"] = SIZE
    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    analyser.runcode(c_code % (type, SIZE, SIZE) , addresses)
    # get the correct answers for the miss rate in part (b)
    accesses = analyser.get_num_accesses()
    misses = analyser.get_num_misses()
    miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
    data['correct_answers']['partb'] = miss_rate
    # miss_rate = analyser.get_approximate_miss_rate(None, SIZE)
    # fractions = ['0', '1/2', '1/4', '1/8', '2', '4', '8']
    # for i in tuple(fractions):
    #     if miss_rate * Fraction(i) > 1:
    #         fractions.remove(i)
    # fractions = sample(fractions, 3)
    # fractions0 = sample(('1', '1/2', '1/4', '1/8', '1/16', '1/32'), 3)
    # data["params"]["rate10"] = str(miss_rate)
    # data["params"]["rate11"] = str(miss_rate * Fraction(fractions[0])) if miss_rate != 0 else fractions0[0]
    # data["params"]["rate12"] = str(miss_rate * Fraction(fractions[1])) if miss_rate != 0 else fractions0[1]
    # data["params"]["rate13"] = str(miss_rate * Fraction(fractions[2])) if miss_rate != 0 else fractions0[2]
####################################################################################
# PART C
    # SIZE in C code
    SIZE = 4*SIZES[2]
    data["params"]["size2"] = SIZE
    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    analyser.runcode(c_code % (type, SIZE, SIZE) , addresses)

    accesses = analyser.get_num_accesses()
    misses = analyser.get_num_misses()
    miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
    data['correct_answers']['partc'] = miss_rate
    # get the correct answers for the miss rate in part (c)
    # miss_rate = analyser.get_approximate_miss_rate(None, SIZE)
    # fractions = ['0', '1/2', '1/4', '1/8', '2', '4', '8']
    # for i in tuple(fractions):
    #     if miss_rate * Fraction(i) > 1:
    #         fractions.remove(i)
    # fractions = sample(fractions, 3)
    # fractions0 = sample(('1', '1/2', '1/4', '1/8', '1/16', '1/32'), 3)
    # data["params"]["rate20"] = str(miss_rate)
    # data["params"]["rate21"] = str(miss_rate * Fraction(fractions[0])) if miss_rate != 0 else fractions0[0]
    # data["params"]["rate22"] = str(miss_rate * Fraction(fractions[1])) if miss_rate != 0 else fractions0[1]
    # data["params"]["rate23"] = str(miss_rate * Fraction(fractions[2])) if miss_rate != 0 else fractions0[2]
####################################################################################
    return data


def grade(data):
    message = ''
    final_score = 0

    # Part A
    message = message + 'Part A\n'
    misses = data["correct_answers"]["parta"]
    submitted = data["submitted_answers"]["parta"]
    score, message = scoreAccessesAndMissesPart_5_percent_tolerance(submitted, misses, message, 'Score')
    final_score += score
    message = message + '\n\n'

    # Part B
    message = message + 'Part B\n'
    misses = data["correct_answers"]["partb"]
    submitted = data["submitted_answers"]["partb"]
    score, message = scoreAccessesAndMissesPart_5_percent_tolerance(submitted, misses, message, 'Score')
    final_score += score
    message = message + '\n\n'

    # Part C
    message = message + 'Part C\n'
    misses = data["correct_answers"]["partc"]
    submitted = data["submitted_answers"]["partc"]
    score, message = scoreAccessesAndMissesPart_5_percent_tolerance(submitted, misses, message, 'Score')
    final_score += score
    message = message + '\n\n'

    final_score = final_score / 3
    data['score'] = final_score
    return message
