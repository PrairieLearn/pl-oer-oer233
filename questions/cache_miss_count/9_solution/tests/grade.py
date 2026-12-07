from importlib import import_module
from random import sample, randint, choice, seed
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
    type = sample(('int', 'double', 'float', 'long long', 'short', 'char'), 1)[0]
    typeSize = getTypeSize(type)

    asso = 2 ** randint(0, 3)
    size = 2**randint(0, 6) * 1024
    bsize = 2**randint(4, 7)
    hexdigits = randint(6, 8)
    addrbits = 4 * hexdigits

    N = sqrt(size * randint(10, 20) / typeSize)
    N = ceil(N / 10) * 10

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
#define N %d
%s A[N][N];    //     %s is %dB
%s total = 0;
for (int i = 0; i < N; i++){
    for (int j = 0 ; j < N ; j++) {
        total += A[i][j];
    }
}''';

    c_code_0 = c_code % (N, type, type, typeSize, type)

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

    data["params"]["N"] = N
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
    else:
        data["correct_answers"]["num_accessesB"] = 0
        data["correct_answers"]["num_missesB"] = 0

    return data


def grade(data):
    message = ''
    misses = data["correct_answers"]["num_missesA"]
    submitted = data["submitted_answers"]["num_missesA"]
    tolerance = 0.05 * misses
    high = misses + tolerance
    low = misses - tolerance

    if submitted <= high and submitted >= low:
        data['score'] = 1
    else:
        data['score'] = 0

    message = 'Score : ' + str(data['score'])
    message += '\nCorrect Answer : ' + str(data["correct_answers"]["num_missesA"])
    return message
