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
    asso = 2
    size = 2**randint(7,9)
    bsize = 2**randint(3, 5)
    hexdigits = randint(6, 8)
    addrbits = 4 * hexdigits

    type = sample(('int', 'float', 'short', 'char'), 1)[0]
    typeSize = getTypeSize(type)

    N = 2*size

    data["params"]["data_type"] = type
    data["params"]["size"] = N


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
    rndAddr0 = tagBits + indexBits + offsetBits
    rndAddr0 = '0x' + format(int(rndAddr0, 2), '0%dX' % hexdigits)
    tagBits = _random_bits_(numTagBits)
    rndAddr1 = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)

    addresses = {"A": rndAddr0, "B": rndAddr1}
####################################################################################
# C CODE
    c_code_dec_base = '''
#define SIZE %d
%s A[SIZE];    //     %s is %dB
%s B[SIZE][SIZE];
//some other stuff happens

%s a_total = 0;
%s b_total = 0;
''';
    c_code_dec = c_code_dec_base % (N, type, type, typeSize, type, type, type)


    c_code_0_display = '''
for(int i = 0; i < SIZE; i++) {
    a_total += A[i];
    for(int j = 0; j < SIZE; j++) {
        b_total += B[i][j];
    }
}''';

    c_code_0_base = '''
#define SIZE %d
%s A[SIZE];    //     %s is %dB
%s B[SIZE][SIZE];
//some other stuff happens

%s a_total = 0;
%s b_total = 0;

for(int i = 0; i < SIZE; i++) {
    a_total += A[i];
    for(int j = 0; j < SIZE; j++) {
        b_total += B[i][j];
    }
}
''';
    c_code_0_run = c_code_0_base % (N, type, type, typeSize, type, type, type)

    c_code_1_display = '''
for(int i = 0; i < SIZE; i++) {
    a_total += A[i];
}
for(int i = 0; i < SIZE; i++) {
    for(int j = 0; j < SIZE; j++) {
        b_total += B[i][j];
    }
}''';

    c_code_1_base = '''
#define SIZE %d
%s A[SIZE];    //     %s is %dB
%s B[SIZE][SIZE];
//some other stuff happens

%s a_total = 0;
%s b_total = 0;

for(int i = 0; i < SIZE; i++) {
    a_total += A[i];
}
for(int i = 0; i < SIZE; i++) {
    for(int j = 0; j < SIZE; j++) {
        b_total += B[i][j];
    }
}''';
    c_code_1_run = c_code_1_base % (N, type, type, typeSize, type, type, type)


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
    data["params"]["code_dec"] = c_code_dec
    data["params"]["code0"] = c_code_0_display
    data["params"]["code1"] = c_code_1_display

    data["params"]["addrA"] = rndAddr0
    data["params"]["addrB"] = rndAddr1

    if use_cachesim:
    ####################################################################################
    # PART A
        analyser0 = Analyser(size, bsize, asso, addrbits)
        analyser0.runcode(c_code_0_run, addresses)
        answer = analyser0.get_log()
        for name in addresses:
            data["correct_answers"]["0num_accesses" + name] = analyser0.get_num_accesses(name)
            data["correct_answers"]["0num_misses" + name] = analyser0.get_num_misses(name)

    ####################################################################################
    # PART B
        analyser1 = Analyser(size, bsize, asso, addrbits)
        analyser1.runcode(c_code_1_run, addresses)
        answer = analyser1.get_log()
        for name in addresses:
            data["correct_answers"]["1num_accesses" + name] = analyser1.get_num_accesses(name)
            data["correct_answers"]["1num_misses" + name] = analyser1.get_num_misses(name)

    else:
        for name in addresses:
            data["correct_answers"]["0num_accesses" + name] = 0
            data["correct_answers"]["0num_misses" + name] = 0
            data["correct_answers"]["1num_accesses" + name] = 0
            data["correct_answers"]["1num_misses" + name] = 0


    return data

def grade(data):
    util = import_module("utility_functions")
    scoreAccessesAndMissesPart_tolerance = util.scoreAccessesAndMissesPart_tolerance

    final_score = 0
    message = ''

    ## part a
    message += "Part A:\n"

    accesses = data["submitted_answers"]["0num_accessesA"]
    correct_accesses = data["correct_answers"]["0num_accessesA"]
    score, message = scoreAccessesAndMissesPart_tolerance(accesses, correct_accesses, message, "Number of Accesses for A")
    final_score += score / 8

    accesses = data["submitted_answers"]["0num_accessesB"]
    correct_accesses = data["correct_answers"]["0num_accessesB"]
    score, message = scoreAccessesAndMissesPart_tolerance(accesses, correct_accesses, message, "Number of Accesses for B")
    final_score += score / 8


    misses = data["submitted_answers"]["0num_missesA"]
    correct_misses = data["correct_answers"]["0num_missesA"]
    score, message = scoreAccessesAndMissesPart_tolerance(misses, correct_misses, message, "Number of Misses for A")
    final_score += score / 8

    misses = data["submitted_answers"]["0num_missesB"]
    correct_misses = data["correct_answers"]["0num_missesB"]
    score, message = scoreAccessesAndMissesPart_tolerance(misses, correct_misses, message, "Number of Misses for B")
    final_score += score / 8

    ## part b
    message += "\n\nPart B:\n"

    accesses = data["submitted_answers"]["1num_accessesA"]
    correct_accesses = data["correct_answers"]["1num_accessesA"]
    score, message = scoreAccessesAndMissesPart_tolerance(accesses, correct_accesses, message, "Number of Accesses for A")
    final_score += score / 8

    accesses = data["submitted_answers"]["1num_accessesB"]
    correct_accesses = data["correct_answers"]["1num_accessesB"]
    score, message = scoreAccessesAndMissesPart_tolerance(accesses, correct_accesses, message, "Number of Accesses for B")
    final_score += score / 8


    misses = data["submitted_answers"]["1num_missesA"]
    correct_misses = data["correct_answers"]["1num_missesA"]
    score, message = scoreAccessesAndMissesPart_tolerance(misses, correct_misses, message, "Number of Misses for A")
    final_score += score / 8

    misses = data["submitted_answers"]["1num_missesB"]
    correct_misses = data["correct_answers"]["1num_missesB"]
    score, message = scoreAccessesAndMissesPart_tolerance(misses, correct_misses, message, "Number of Misses for B")
    final_score += score / 8

    data["score"] = final_score
    return message
