from importlib import import_module
from random import sample, randint, choice, seed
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
# C CODE 0
    # randomly choose a type
    type = choice(('int', 'double', 'float', 'long long', 'short', 'char'))
    # randomly choose row or column traversal
    traversal = randint(0,1)
    if traversal == 0:
        outer_loop = 'int i = 0; i < ROW ; i ++'
        inner_loop = 'int j = 0; j < COL ; j ++'
    else:
        inner_loop = 'int i = 0; i < ROW ; i ++'
        outer_loop = 'int j = 0; j < COL ; j ++'
    # the given C code
    c_code0 = '''
%s A[ROW][COL], total = 0;
for (%s) {
    for (%s) {
        total += A[i][j];
    }
}''' % (type, outer_loop, inner_loop)

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size
    data["params"]["asso"] = asso
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code0"] = c_code0
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]

    # Make ROWS large, so data structure is bigger than the cache
    row_list = [2,3,10,11,12]
    ROW = 2**choice(row_list)
    data["params"]["ROW0"] = str(ROW)
    # COL is larger than a cache block
#    COL = 2**randint(log_2(bsize // SIZEOF[type]), log_2(bsize // SIZEOF[type])+3)
    col_list = [2,3,4]
    COL = 2**choice(col_list)
    data["params"]["COL0"] = str(COL)


    if use_cachesim:
    ####################################################################################
    # PART A
        # initialize the analyser with given configuration
        analyser = Analyser(size, bsize, asso, addrbits)
        # run the given C code till it halts
        c_code0_ = c_code0.replace('ROW', str(ROW)).replace('COL', str(COL))
        analyser.runcode(c_code0_ , addresses)
        # get the correct answers for the miss rate in part (a)
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['parta'] = miss_rate #analyser.get_approximate_miss_rate(None, bsize)
    else:
        data['correct_answers']['parta'] = 0

####################################################################################
# C CODE 1
    # randomly choose row or column traversal
    if traversal == 1:
        outer_loop = 'int i = 0; i < ROW ; i ++'
        inner_loop = 'int j = 0; j < COL ; j ++'
    else:
        inner_loop = 'int i = 0; i < ROW ; i ++'
        outer_loop = 'int j = 0; j < COL ; j ++'
    # the given C code
    c_code1 = '''
%s A[ROW][COL], total = 0;
for (%s) {
    for (%s) {
        total += A[i][j];
    }
}''' % (type, outer_loop, inner_loop)

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size
    data["params"]["asso"] = asso
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code1"] = c_code1
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]

    if use_cachesim:
    ####################################################################################
    # PART B
        # initialize the analyser with given configuration
        analyser = Analyser(size, bsize, asso, addrbits)
        # run the given C code till it halts
        c_code1_ = c_code1.replace('ROW', str(ROW)).replace('COL', str(COL))
        analyser.runcode(c_code1_ , addresses)
        # get the correct answers for the miss rate in part (a)
        accesses = analyser.get_num_accesses()
        misses = analyser.get_num_misses()
        miss_rate = misses / accesses # analyser.get_approximate_miss_rate(None, bsize)
        data['correct_answers']['partb'] = miss_rate #analyser.get_approximate_miss_rate(None, bsize)
    else:
        data['correct_answers']['partb'] = 0

    return data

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
