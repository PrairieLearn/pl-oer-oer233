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
    MINSIZE = size // getTypeSize(type) // 4    # Quater of cache size
    MAXSIZE = size // getTypeSize(type) // 2    # Half of cache size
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

    if use_cachesim:
        analyser = Analyser(size, bsize, asso, addrbits)
        # run the given C code till it halts
        analyser.runcode(c_code % (type, SIZE, SIZE) , addresses)
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['parta'] = miss_rate

    else:
        data['correct_answers']['parta'] = 0

####################################################################################
# PART B
    # SIZE in C code
    SIZE = 4*SIZES[1]
    data["params"]["size1"] = SIZE
    # initialize the analyser with given configuration
    if use_cachesim:
        analyser = Analyser(size, bsize, asso, addrbits)
        # run the given C code till it halts
        analyser.runcode(c_code % (type, SIZE, SIZE) , addresses)
        # get the correct answers for the miss rate in part (b)
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['partb'] = miss_rate

    else:
        data['correct_answers']['partb'] = 0

####################################################################################
# PART C
    # SIZE in C code
    SIZE = 4*SIZES[2]
    data["params"]["size2"] = SIZE
    # initialize the analyser with given configuration
    if use_cachesim:
        analyser = Analyser(size, bsize, asso, addrbits)
        # run the given C code till it halts
        analyser.runcode(c_code % (type, SIZE, SIZE) , addresses)

        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['partc'] = miss_rate
    else:
        data['correct_answers']['partc'] = 0

    return data


def grade(data):
    util = import_module("utility_functions")
    scoreAccessesAndMissesPart_tolerance = util.scoreAccessesAndMissesPart_tolerance
    message = ''
    final_score = 0

    # Part A
    message = message + 'Part A\n'
    misses = data["correct_answers"]["parta"]
    submitted = data["submitted_answers"]["parta"]
    score, message = scoreAccessesAndMissesPart_tolerance(submitted, misses, message, 'Score')
    final_score += score
    message = message + '\n\n'

    # Part B
    message = message + 'Part B\n'
    misses = data["correct_answers"]["partb"]
    submitted = data["submitted_answers"]["partb"]
    score, message = scoreAccessesAndMissesPart_tolerance(submitted, misses, message, 'Score')
    final_score += score
    message = message + '\n\n'

    # Part C
    message = message + 'Part C\n'
    misses = data["correct_answers"]["partc"]
    submitted = data["submitted_answers"]["partc"]
    score, message = scoreAccessesAndMissesPart_tolerance(submitted, misses, message, 'Score')
    final_score += score
    message = message + '\n\n'

    final_score = final_score / 3
    data['score'] = final_score
    return message
