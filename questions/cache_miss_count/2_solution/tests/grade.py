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

## Question code starts here
####################################################################################
# CACHE CONFIGURATION
    type = sample(('int', 'double', 'float', 'long long', 'short', 'char'), 1)[0]
    typeSize = getTypeSize(type)

    asso = 2**randint(0, 2)
    size = 2**randint(0, 3) * 1024
    bsize = 2**randint(3, 4) * typeSize
    hexdigits = randint(6, 8)
    addrbits = 4 * hexdigits

    N = (size * randint(1000,2000) / 100) / typeSize
    N = (int(N) // 10) * 10

    numberInBlock = bsize // typeSize
    stride0 = randint(2, numberInBlock - 1)
    stride1 = randint(numberInBlock, 2 * numberInBlock - 1)
    stride2 = randint(2*numberInBlock, 3 * numberInBlock - 1)

####################################################################################
# GENERATE ADDRESSES
    def _random_bits_(numBits): return format(
        randint(0, (1 << numBits) - 1), '0%db' % numBits)

    cache_config = CacheConfig(size, bsize, asso, addrbits)
    numIndexBits = cache_config.get_num_index_bits()
    numOffsetBits = cache_config.get_num_block_offset_bits()
    numTagBits = cache_config.get_num_tag_bits()

    indexBits = '0' * numIndexBits
    offsetBits = '0' * numOffsetBits
    tagBits = _random_bits_(numTagBits)
    rndAddr1 = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)

    addresses = {"A": rndAddr1}
####################################################################################
# C CODE
    c_code = '''
#define SIZE %d
#define STRIDE %d
%s A[SIZE];    //     %s is %dB
%s total = 0;
for (int j = 0; j < STRIDE; j++){
    for (int i = 0 ; (i + j) < SIZE ; i+= STRIDE) {
        total += A[i + j];
    }
}''';

    c_code_0 = c_code % (N, stride0, type, type, typeSize, type)
    c_code_1 = c_code % (N, stride1, type, type, typeSize, type)
    c_code_2 = c_code % (N, stride2, type, type, typeSize, type)

    # the following are corresbonding parameters in the question.html
    if size >= 1024:
        data["params"]["size"] = str(size//1024) + "KB"
    else:
        data["params"]["size"] = str(size) + "B"
    if asso == 1:
        data['params']['cachetype'] = 'direct-mapped'
    else:
        data['params']['cachetype'] = '$' + str(asso) + '$-way set associative'

    data["params"]["bsize"] = bsize
    data["params"]["code"] = c_code_0

    data["params"]["stride0"] = stride0
    data["params"]["stride1"] = stride1
    data["params"]["stride2"] = stride2
    data["params"]["addrA"] = rndAddr1

    if use_cachesim:
    ####################################################################################
    # PART A
        analyser = Analyser(size, bsize, asso, addrbits)
        analyser.runcode(c_code_0, addresses)
        answer = analyser.get_log()
        data["correct_answers"]["num_accessesA"] = analyser.get_num_accesses()
        data["correct_answers"]["num_missesA"] = analyser.get_num_misses()
    ####################################################################################
    # PART B
        analyser = Analyser(size, bsize, asso, addrbits)
        analyser.runcode(c_code_1, addresses)
        answer = analyser.get_log()
        data["correct_answers"]["num_accessesB"] = analyser.get_num_accesses()
        data["correct_answers"]["num_missesB"] = analyser.get_num_misses()

    else:
        data["correct_answers"]["num_accessesA"] = 0
        data["correct_answers"]["num_missesA"] = 0
        data["correct_answers"]["num_accessesB"] = 0
        data["correct_answers"]["num_missesB"] = 0

####################################################################################
# PART C
    # analyser = Analyser(size, bsize, asso, addrbits)
    # analyser.runcode(c_code_2, addresses)
    # answer = analyser.get_log()
    # data["correct_answers"]["num_accessesC"] = analyser.get_num_accesses()
    # data["correct_answers"]["num_missesC"] = analyser.get_num_misses()

    return data

def grade(data):
    final_score = 0
    message = ''

       ## Part A:
    message = message + 'Part A:\n'
    misses = data["correct_answers"]["num_missesA"]
    submitted = data["submitted_answers"]["num_missesA"]
    tolerance = 0.05 * misses
    high = misses + tolerance
    low = misses - tolerance

    if submitted <= high and submitted >= low:
        final_score = final_score + 1
        message = message + 'Score : 1'
    else:
        message = message + 'Score : 0'

    message += '\nCorrect Answer : ' + str(misses) + '\n'

    message = message + '\n\n\n'

    ## Part B:
    message = message + 'Part B:\n'
    misses = data["correct_answers"]["num_missesB"]
    submitted = data["submitted_answers"]["num_missesB"]
    tolerance = 0.05 * misses
    high = misses + tolerance
    low = misses - tolerance

    if submitted <= high and submitted >= low:
        final_score = final_score + 1
        message = message + 'Score : 1'
    else:
        message = message + 'Score : 0'

    message += '\nCorrect Answer : ' + str(misses) + '\n'


    final_score = final_score / 2

    data['score'] = final_score

    return message
