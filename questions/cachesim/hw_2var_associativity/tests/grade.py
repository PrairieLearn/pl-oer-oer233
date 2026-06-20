from importlib import import_module
from random import sample, randint, choice, seed, shuffle
from math import log2, sqrt, ceil

def generate(data, use_cachesim = True):
    generator_seed = data['params']['generator_seed']
    seed(generator_seed)

    if use_cachesim:
        Analyser = import_module("analyser").Analyser
        util = import_module("utility_functions")
    else:
        util = import_module("cachesim.utility_functions")

    getTypeSize = util.getTypeSize
    CacheConfig = util.CacheConfig

## Question code starts here
####################################################################################
# CACHE CONFIGURATION
    # Associativities
    assos = sample((1, 2, 4), 2)
    data["params"]["asso0"] = assos[0]
    data["params"]["asso1"] = assos[1]
    # Cache size, ranged from 64B to 512B
    size = 2**randint(7, 9)
    # Block size, ranged from 8B to 64B
    bsize = 2**randint(3, 6 if size > 128 else 4)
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
    cache_config = CacheConfig(size, bsize, min(assos), addrbits)
    numIndexBits = cache_config.get_num_index_bits()
    numOffsetBits = cache_config.get_num_block_offset_bits()
    numTagBits = cache_config.get_num_tag_bits()
    # randomly generate index bits and offset bits as fixed-width binary strings
    indexBits1 = _random_bits_(numIndexBits)
    indexBits2 = _random_bits_(numIndexBits)
    # offset
    offsetBits1 = '0' * numOffsetBits if numOffsetBits <= 3 else _random_bits_(
        numOffsetBits - 3)+'0'*3
    offsetBits2 = '0' * numOffsetBits if numOffsetBits <= 3 else _random_bits_(
        numOffsetBits - 3)+'0'*3
    # tag
    tagBits1 = _random_bits_(numTagBits)
    tagBits2 = _random_bits_(numTagBits)
    # generate first address
    rndAddr1 = tagBits1 + indexBits1 + offsetBits1
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)
    # the second address may or may not have the same index and offset as address 1 (probability 1/4)
    rndAddr2 = tagBits2 + choice([indexBits1 + offsetBits1] * 3 + [indexBits2 + offsetBits2])
    rndAddr2 = '0x' + format(int(rndAddr2, 2), '0%dX' % hexdigits)

    # The beginning addresses for arrays
    # !! MODIFY THE VARIABLE NAMES IF CHANGING C CODE !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    addresses = {"A": rndAddr1, 'B': rndAddr2}
####################################################################################
# C CODE
    # randomly choose a type
    type = choice(('int', 'double', 'float', 'long long', 'short', 'char'))
    # randomly choose a size ranged from 4 to 16
    SIZE = choice([4, 8, 16])
    # the given C code
    c_code = '''
#define SIZE %d
%s A[SIZE], B[SIZE];
int total = 0;
for (int i = 0 ; i < SIZE ; i ++) {
    total += A[i];
    total += B[i];
}''' % (SIZE, type)

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code"] = c_code
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]

    if use_cachesim:
    ####################################################################################
    # PART A
        # initialize the analyser with given configuration
        analyser = Analyser(size, bsize, assos[0], addrbits)
        # run the given C code till it halts
        analyser.runcode(c_code, addresses)
        # get the correct answers for the miss rate in part (a)
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['parta'] = miss_rate #analyser.get_approximate_miss_rate(None, bsize)

    ####################################################################################
    # PART B
        # initialize the analyser with given configuration
        analyser = Analyser(size, bsize, assos[1], addrbits)
        # run the given C code till it halts
        analyser.runcode(c_code, addresses)
        # get the correct answers for the miss rate in part (b)
    #     accesses = analyser.get_num_accesses()
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['partb'] = miss_rate #analyser.get_approximate_miss_rate(None, bsize)#analyser.get_approximate_miss_rate(None, bsize)

    else:
        data['correct_answers']['parta'] = 0 #analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['partb'] = 0 #analyser.get_approximate_miss_rate(None, bsize)

def grade(data):
    message = ''
    final_score = 0

    # Part A
    message = message + 'Part A\n'
    misses = data["correct_answers"]["parta"]
    submitted = data["submitted_answers"]["parta"]
    tolerance = 0.05 * misses
    high = misses + tolerance
    low = misses - tolerance

    if submitted <= high and submitted >= low:
        final_score = final_score + 1
        message = message + 'Score : 1\n'
    else:
        message = message + 'Score : 0\n'

    message = message + '\n\n'

    # Part B
    message = message + 'Part B\n'
    misses = data["correct_answers"]["partb"]
    submitted = data["submitted_answers"]["partb"]
    tolerance = 0.05 * misses
    high = misses + tolerance
    low = misses - tolerance

    if submitted <= high and submitted >= low:
        final_score = final_score + 1
        message = message + 'Score : 1\n'
    else:
        message = message + 'Score : 0\n'

    final_score = final_score / 2
    data['score'] = final_score
    return message
