from importlib import import_module
from random import sample, randint, choice, seed, shuffle
from math import log2, sqrt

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
####################################################################################
# CACHE CONFIGURATION
    # Associativity, ranged from 1way to 2way
    asso = 2**randint(0, 1)
    # Cache size, ranged from 128B to 512B
    size = 2**randint(7, 9)
    # Block size, ranged from 16B to 64B
    bsize = 2**randint(4, 6)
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
    # randomly choose row or column traversal
    traversal = ['ROW', 'COL']
    shuffle(traversal)
    if traversal[0] == 'ROW':
        A_indice = '[i][j]'
    else:
        A_indice = '[j][i]'
    # the given C code
    c_code = '''
%s A[ROW][COL], total = 0;
for (int i = 0 ; i < %s ; i ++) {
    for (int j = 0 ; j < %s ; j ++) {
        total += A%s;
    }
}''' % (type, traversal[0], traversal[1], A_indice)

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size
    data["params"]["asso"] = asso
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code"] = c_code
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]
####################################################################################
# PART A
    # ROW is supposed to be smaller than the block size (and be a multiple of 2)
    ROW = 2**choice(range(1, int(log2(bsize // getTypeSize(type))) + 1))
    data["params"]["ROW0"] = ROW
    # COL is supposed to be smaller than the cache size
    COL = 2**randint(2, int(log2(size // getTypeSize(type))))
    data["params"]["COL0"] = COL
    # initialize the analyser with given configuration
    if use_cachesim:
        analyser = Analyser(size, bsize, asso, addrbits)
        # run the given C code till it halts
        c_code_ = c_code.replace('ROW', str(ROW)).replace('COL', str(COL))
        analyser.runcode(c_code_ , addresses)
    # get the correct answers for the miss rate in part (a)
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['parta'] = miss_rate
    else:
        data['correct_answers']['parta'] = 0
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
    # ROW is supposed to be larger than the block size (and be a multiple of 2)
    ROW = 2**randint(int(log2(bsize // getTypeSize(type))) + 1, int(log2(bsize)) + 2)
    data["params"]["ROW1"] = ROW
    # COL is supposed to be smaller than the cache size (not changed)
    data["params"]["COL1"] = COL
    c_code_ = c_code.replace('ROW', str(ROW)).replace('COL', str(COL))
    data['correct_answers']['b_code'] = c_code_
    # initialize the analyser with given configuration
    if use_cachesim:
        analyser = Analyser(size, bsize, asso, addrbits)
        # run the given C code till it halts
        analyser.runcode(c_code_ , addresses)
        # get the correct answers for the miss rate in part (b)
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['b_accesses'] = accesses
        data['correct_answers']['b_misses'] = misses
        data['correct_answers']['partb'] = miss_rate
    else:
        data['correct_answers']['b_accesses'] = 0
        data['correct_answers']['b_misses'] = 0
        data['correct_answers']['partb'] = 0
#     miss_rate = 0 # analyser.get_approximate_miss_rate(None, bsize)
#     fractions = ['0', '1/2', '1/4', '1/8', '2', '4', '8']
#     for i in tuple(fractions):
#         if miss_rate * Fraction(i) > 1:
#             fractions.remove(i)
#     fractions = sample(fractions, 3)
#     fractions0 = sample(('1', '1/2', '1/4', '1/8', '1/16', '1/32'), 3)
#     data["params"]["rate10"] = str(miss_rate)
#     data["params"]["rate11"] = str(miss_rate * Fraction(fractions[0])) if miss_rate != 0 else fractions0[0]
#     data["params"]["rate12"] = str(miss_rate * Fraction(fractions[1])) if miss_rate != 0 else fractions0[1]
#     data["params"]["rate13"] = str(miss_rate * Fraction(fractions[2])) if miss_rate != 0 else fractions0[2]
# ####################################################################################
#     return data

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
    message += 'Correct Answer : ' + str(data["correct_answers"]["parta"]) + '\n'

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
    message += 'Correct Answer : ' + str(data["correct_answers"]["partb"]) + '\n'

    final_score = final_score / 2
    data['score'] = final_score
    return message
