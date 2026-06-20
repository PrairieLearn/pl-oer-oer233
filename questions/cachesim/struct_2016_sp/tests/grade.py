import sys
sys.path.append("/cachesim")
from analyser import Analyser, ArrayWrapper
from utility_functions import getTypeSize, scoreAccessesAndMissesPart, scoreAddressSequence
from cachesim import CacheConfig
from random import sample, randint, choice, seed
from math import log2, sqrt
import re


def generate(data):
    generator_seed = data['params']['generator_seed']
    seed(generator_seed)

####################################################################################
# CACHE CONFIGURATION
    # Associativity, ranged from 1way to 4way
    asso = 2**randint(0, 2)
    # Cache size, ranged from 1KB to 32KB
    # if associativity = 1, the cache size cannot be < 16KB; otherwise, part(b) will fail
    size = 2**randint(0 if asso > 1 else 4, 5) * 1024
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
    # we must make sure three addresses have the same offset bits
    tagBits = _random_bits_(numTagBits)
    rndAddr1 = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)
    tagBits = _random_bits_(numTagBits)
    rndAddr2 = tagBits + indexBits + offsetBits
    rndAddr2 = '0x' + format(int(rndAddr2, 2), '0%dX' % hexdigits)

    # The beginning addresses for arrays
    # !! MODIFY THE VARIABLE NAMES IF CHANGING C CODE !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    addresses = {"all_pokemon": rndAddr1, "hp_needed": rndAddr2}
####################################################################################
# C CODE
    # constant N in C code
    N = 151
    # randomly choose four types
    types = sample(['int', 'double', 'float', 'long long', 'short', 'char'], k=4)
    # the given C code
    c_code = '''
#define N %d
struct pokemon {%s level; %s hp;};
struct pokemon all_pokemon[N];
int hp_needed = get_needed_hp();
for (int i = 0 ; i < N ; i++) {
    if (all_pokemon[i].level < 100) { // IF 1
        if (all_pokemon[i].hp >= hp_needed) { // IF 2
            all_pokemon[i].level ++;
        }
    }
}''' % (N, types[0], types[1])
    c_code_real = '''
#define N %d
struct pokemon {%s level; %s hp;};
struct pokemon all_pokemon[N];
for (int i = 0 ; i < N ; i++) {
    all_pokemon[i].level;
    if ( i < 80 ) { // IF 1
        all_pokemon[i].hp;
        if ( i < 17 ) { // IF 2
            all_pokemon[i].level ++;
        }
    }
}'''

    # the following are corresbonding parameters in the question.html
    data["params"]["size"] = size//1024
    data["params"]["asso"] = asso
    data["params"]["bsize"] = bsize
    data["params"]["addrbits"] = addrbits
    data["params"]["code"] = c_code
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]
####################################################################################
# PART A
    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    analyser.runcode(c_code_real  % (N, types[0], types[1]) , addresses)
    # get back the log
    answer = analyser.get_log()
    # get the correct answers for the number of accesses and misses in part (a)
    for name in addresses:
        data["correct_answers"]["num_accesses" + name] = analyser.get_num_accesses(name)
        data["correct_answers"]["num_misses" + name] = analyser.get_num_misses(name)
####################################################################################
# PART B
    data["params"]["type0"] = types[2]
    data["params"]["type1"] = types[3]
    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    analyser.runcode(c_code_real  % (N, types[2], types[1]), addresses)
    # get back the log
    answer = analyser.get_log()
    data["correct_answers"]["new_num_misses1"] = analyser.get_num_misses()
    # get total number of accesses and misses for testing purposes
    # data["correct_answers"]["num_accesses"] = analyser.get_num_accesses()
    # data["correct_answers"]["num_misses"] = analyser.get_num_misses()

    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    analyser.runcode(c_code_real  % (N, types[0], types[3]), addresses)
    # get back the log
    answer = analyser.get_log()
    data["correct_answers"]["new_num_misses2"] = analyser.get_num_misses()
####################################################################################
# PART C
    c_code_real = '''
#define N %d
struct pokemon {%s level; %s hp;};
struct pokemon all_pokemon[N];
int hp_needed[1];
for (int i = 0 ; i < N ; i++) {
    all_pokemon[i].level;
    all_pokemon[i].hp;
    hp_needed[0];
    all_pokemon[i].level ++;
}''' % (N, types[0], types[1])
    # initialize the analyser with given configuration
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    analyser.runcode(c_code_real, addresses)
    # get back the log
    answer = analyser.get_log()
    data["correct_answers"]["new_num_misses3"] = analyser.get_num_misses()
####################################################################################
    return data


def grade(data):
    final_score = 0
    message = ''

    ## Part A:
    message += 'Part A:\n'
    accesses = data["submitted_answers"]["num_accessesall_pokemon"]
    correct_accesses = data["correct_answers"]["num_accessesall_pokemon"]

    score, message = scoreAccessesAndMissesPart(accesses, correct_accesses, message, 'Num of Accesses')
    final_score = final_score + score * (0.5 / 3)

    misses = data["submitted_answers"]["num_missesall_pokemon"]
    correct_misses = data["correct_answers"]["num_missesall_pokemon"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Num of Misses')
    final_score = final_score + score * (0.5 * 2 / 3)

    ## Part B:
    message += '\n\nPart B:\n'
    misses = data["submitted_answers"]["new_num_misses1"]
    correct_misses = data["correct_answers"]["new_num_misses1"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Num of Misses')
    final_score = final_score + score * 0.2

    misses = data["submitted_answers"]["new_num_misses2"]
    correct_misses = data["correct_answers"]["new_num_misses2"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Num of Misses')
    final_score = final_score + score * 0.2

    ## Part C
    message += '\n\nPart C:\n'
    misses = data["submitted_answers"]["new_num_misses3"]
    correct_misses = data["correct_answers"]["new_num_misses3"]
    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Num of Misses')

    final_score = final_score + score * 0.1

    data["score"] = final_score


    # Solution Printing
    message += '\n\n____________________________________________________________________________________\n'
    message += 'Solution (This section of feedback will only appear on Practice Exam):\n\n'

    ## Part A:
    message += 'Part A:\n'
    correct_accesses = data["correct_answers"]["num_accessesall_pokemon"]
    message += 'Num of Accesses: ' + str(correct_accesses) + '\n'

    correct_misses = data["correct_answers"]["num_missesall_pokemon"]
    message += 'Num of Misses: ' + str(correct_misses) + '\n'

    ## Part B:
    message += '\n\nPart B:\n'
    correct_misses = data["correct_answers"]["new_num_misses1"]
    message += 'Num of Misses : ' + str(correct_misses) + '\n'

    correct_misses = data["correct_answers"]["new_num_misses2"]
    message += 'Num of Misses : ' + str(correct_misses) + '\n'

    ## Part C:
    message += '\n\nPart C:\n'
    correct_misses = data["correct_answers"]["new_num_misses3"]
    message += 'Number of Misses: ' + str(correct_misses) + '\n'

    return message
