from analyser import Analyser, ArrayWrapper
from utility_functions import getTypeSize, scoreAccessesAndMissesPart, scoreAddressSequence, printAddressSequence
from cachesim import CacheConfig, extract_index, extract_block_offset, extract_tag
from random import sample, randint, choice, seed
from math import log2, sqrt
import re


def generate(data):
    generator_seed = data['params']['generator_seed']
    seed(generator_seed)
####################################################################################
# CACHE CONFIGURATION
    # Associativity, ranged from 2way to 4way
    asso = 2**randint(1, 2)
    # Cache size, ranged from 1KB to 16KB
    size = 2**randint(0, 4) * 1024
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
    # make sure the offset is divisible by 8 and every address has the same offset
    offsetBits = '0' * numOffsetBits if numOffsetBits <= 3 else _random_bits_(
        numOffsetBits - 3)+'0'*3
    # randomly generate tag bits to produce addresses
    # we must make sure three addresses have the the offset bits
    tagBits = _random_bits_(numTagBits)
    rndAddr1 = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)
    # Array B starts at the same index bits as Array A
    tagBits = _random_bits_(numTagBits)
    rndAddr2 = tagBits + indexBits + offsetBits
    rndAddr2 = '0x' + format(int(rndAddr2, 2), '0%dX' % hexdigits)

    # The beginning addresses for arrays
    # !! MODIFY THE VARIABLE NAMES IF CHANGING C CODE !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    addresses = {"A": rndAddr1,
                 "B": rndAddr2}
####################################################################################
# C CODE
    # constant N in C code
    M = 4
    # constant N in C code
    N = 64
    # the number of iterations needed in part (b)
    # after this iteration, analyser pauses and checks which elements are in the cache
    itr = 1
    # randomly choose a types
    type = choice(('int', 'double', 'float', 'long long', 'short', 'char'))
    # the given C code
    c_code = '''
#define M %d
#define N %d
%s A[N][N], B[M];
for (int k = 0 ; k < M; k++) { // Loop 1
    for (int i = 0; i < N; i+= pow(2,k)) { // Loop 2
        for (int j = 0; j < N; j+= pow(2,k)) { // Loop 3
            B[k] += A[i][j];
        }
    }
}''' % (M, N, type)

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size//1024
    data["params"]["asso"] = asso
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code"] = c_code
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]
####################################################################################
# PART A & B
    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    _c_code = c_code.replace("for (int k = 0 ; k < M; k++)", "for (int k = 0; k < 1; k++)")
    analyser.runcode(_c_code, addresses)
    base = analyser.get_num_accesses()

    analyser.reset()
    varList = analyser.runcode(c_code, addresses)
    # get back the log
    answer = analyser.get_log()
    # get the correct answers for first several accesses in part (a)
    for i in range(6):
        accessNumber = base + i
        data["correct_answers"]["addr" + str(i)] = format(answer[accessNumber]['address'], '0%dX' % hexdigits)
        data["params"]["hit" + str(i)] = "true" if answer[accessNumber]['hit'] else "false"
        data["params"]["miss" + str(i)] = "false" if answer[accessNumber]['hit'] else "true"
    # Part B

    for name in addresses:
        data["correct_answers"]["num_accesses" + name] = analyser.get_num_accesses(name)
        data["correct_answers"]["num_misses" + name] = analyser.get_num_misses(name)
####################################################################################
# PART C
    # change the analyser to direct-mapped
    analyser = Analyser(size, bsize, 1, addrbits)
    # re-run the modified code
    analyser.runcode(c_code, addresses)
    # get the correct answer for the new number of misses
    data["correct_answers"]["new_num_misses"] = analyser.get_num_misses()
####################################################################################
# PART D
    # the modified C code
    c_code = '''
#define M %d
#define N %d
%s A[N][N], B[M];
for (int k = 0 ; k < M; k++) { // Loop 1
    for (int j = 0; j < N; j+= pow(2,k)) { // Loop 3
        for (int i = 0; i < N; i+= pow(2,k)) { // Loop 2
            B[k] += A[i][j];
        }
    }
}''' % (M, N, type)
    # reset analyser for re-running code
    analyser = Analyser(size, bsize, asso, addrbits)
    # re-run the modified code
    analyser.runcode(c_code, addresses)
    # get the correct answer for the new number of misses
    data["correct_answers"]["new_num_misses1"] = analyser.get_num_misses()
####################################################################################
    return data

def grade(data):
    final_score = 0

    ## Part A:
    data ,score = scoreAddressSequence(data, 6);
    final_score = final_score + (score / 6) * 0.2


    ## Part B:
    accesses = data["submitted_answers"]["num_accessesA"]
    correct_accesses = data["correct_answers"]["num_accessesA"]

    score = scoreAccessesAndMissesPart(accesses, correct_accesses)
    final_score = final_score + score * (0.5 / 6)

    misses = data["submitted_answers"]["num_missesA"]
    correct_misses = data["correct_answers"]["num_missesA"]

    score = scoreAccessesAndMissesPart(misses, correct_misses)
    final_score = final_score + score * (0.5 * 2 / 6)

    accesses = data["submitted_answers"]["num_accessesB"]
    correct_accesses = data["correct_answers"]["num_accessesB"]

    score = scoreAccessesAndMissesPart(accesses, correct_accesses)
    final_score = final_score + score * (0.5 / 6)

    misses = data["submitted_answers"]["num_missesB"]
    correct_misses = data["correct_answers"]["num_missesB"]

    score = scoreAccessesAndMissesPart(misses, correct_misses)
    final_score = final_score + score * (0.5 * 2 / 6)

    ## Part C:
    misses = data["submitted_answers"]["new_num_misses"]
    correct_misses = data["correct_answers"]["new_num_misses"]

    score = scoreAccessesAndMissesPart(misses, correct_misses)
    final_score = final_score + score * 0.2

    ## Part D
    misses = data["submitted_answers"]["new_num_misses1"]
    correct_misses = data["correct_answers"]["new_num_misses1"]

    score = scoreAccessesAndMissesPart(misses, correct_misses)
    final_score = final_score + score * 0.1

    data["score"] = final_score
    return data

def grade(data):
    final_score = 0
    message = ''

    ## Part A:
    message = message + 'Part A:\n'
    score, message = scoreAddressSequence(data, 6, message);
    final_score = final_score + (score / 6) * 0.2


    ## Part B:
    message = message + 'Part B:\n'

    accesses = data["submitted_answers"]["num_accessesA"]
    correct_accesses = data["correct_answers"]["num_accessesA"]

    score, message = scoreAccessesAndMissesPart(accesses, correct_accesses, message, 'Number of Accesses for A')
    final_score = final_score + score * (0.5 / 6)

    misses = data["submitted_answers"]["num_missesA"]
    correct_misses = data["correct_answers"]["num_missesA"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Number of Misses for A')
    final_score = final_score + score * (0.5 * 2 / 6)

    accesses = data["submitted_answers"]["num_accessesB"]
    correct_accesses = data["correct_answers"]["num_accessesB"]

    score, message = scoreAccessesAndMissesPart(accesses, correct_accesses, message, 'Number of Accesses for B')
    final_score = final_score + score * (0.5 / 6)

    misses = data["submitted_answers"]["num_missesB"]
    correct_misses = data["correct_answers"]["num_missesB"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Number of Misses for B')
    final_score = final_score + score * (0.5 * 2 / 6)

    ## Part C:
    message = message + '\n\nPart C:\n'

    misses = data["submitted_answers"]["new_num_misses"]
    correct_misses = data["correct_answers"]["new_num_misses"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Number of Misses')
    final_score = final_score + score * 0.2

    ## Part D
    message = message + '\n\nPart D:\n'

    misses = data["submitted_answers"]["new_num_misses1"]
    correct_misses = data["correct_answers"]["new_num_misses1"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Number of Misses')
    final_score = final_score + score * 0.1

    data["score"] = final_score

    # Solution Printing
    message += '\n\n____________________________________________________________________________________\n'
    message += 'Solution (This section of feedback will only appear on Practice Exam):\n\n'

    ## Part A:
    message += 'Part A:\n'
    message = printAddressSequence(data, 6, message)

    ## Part B:
    message += 'Part B:\n'
    correct_accesses = data["correct_answers"]["num_accessesA"]
    message += 'Number of Accesses for A: ' + str(correct_accesses) + '\n'

    correct_misses = data["correct_answers"]["num_missesA"]
    message += 'Number of Misses for A: ' + str(correct_misses) + '\n'

    correct_accesses = data["correct_answers"]["num_accessesB"]
    message += 'Number of Accesses for B: ' + str(correct_accesses) + '\n'

    correct_misses = data["correct_answers"]["num_missesB"]
    message += 'Number of Misses for B: ' + str(correct_misses) + '\n'

    ## Part C:
    message += '\n\nPart C:\n'
    correct_misses = data["correct_answers"]["new_num_misses"]
    message += 'Number of Misses: ' + str(correct_misses) + '\n'

    ## Part D
    message += '\n\nPart D:\n'
    correct_misses = data["correct_answers"]["new_num_misses1"]
    message += 'Number of Misses: ' + str(correct_misses) + '\n'

    return message
