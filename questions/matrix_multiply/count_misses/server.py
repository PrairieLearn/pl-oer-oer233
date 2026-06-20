from random import sample, randint, choice
import math
from cachesim.utility_functions import CacheConfig, scoreAccessesAndMissesPart_basic, scoreAddressSequence_basic

def generate(data):
    bsize = 16
    data_type = 'float'
    typeSize = 4
    asso = 4
    numberInBlock = bsize / typeSize
    size = 2 * 1024
    N = 1080

    TILE_SIZE = 8

    hexdigits = randint(6, 8)
    # Address length, ranged from 24bit to 32bit
    addrbits = 4 * hexdigits

    c_code = '''
#define N %d
%s A[N * N], B[N * N], C[N * N]; // %s is %dB

for (int i = 0; i < N; i++) {
    for (int j = 0; j < N; j++) {
        for (int k = 0; k < N; k++) {
            C[i*N + j] += A[i*N + k] * B[k*N + j];
        }
    }
}''' % (N, data_type, data_type, typeSize)
###################################################################################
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
    # offsetBits = '0' * numOffsetBits if numOffsetBits <= 3 else _random_bits_(
    #     numOffsetBits - 3)+'0'*3
    offsetBits = '0' * numOffsetBits
    # randomly generate tag bits to produce addresses
    # we must make sure three addresses have the same offset bits
    tagBits = _random_bits_(numTagBits)
    rndAddr1_int = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1_int, 2), '0%dX' % hexdigits)
    # Array B starts at the same index bits as Array A
    tagBits = _random_bits_(numTagBits)
    rndAddr2_int = tagBits + indexBits + offsetBits
    rndAddr2 = '0x' + format(int(rndAddr2_int, 2), '0%dX' % hexdigits)
    # Array C also starts at the same index bits as Array A
    tagBits = _random_bits_(numTagBits)
    rndAddr3_int = tagBits + indexBits + offsetBits
    rndAddr3 = '0x' + format(int(rndAddr3_int, 2), '0%dX' % hexdigits)

    # The beginning addresses for arrays
    # !! MODIFY THE VARIABLE NAMES IF CHANGING C CODE !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    addresses = {"A": rndAddr1,
                 "B": rndAddr2,
                 "C": rndAddr3}

    # first 7 addresses
    data["correct_answers"]["addr0"] = format(int(rndAddr3_int, 2), '0%dX' % hexdigits)
    data["params"]["hit0"] = "false"
    data["params"]["miss0"] = "true"

    data["correct_answers"]["addr1"] = format(int(rndAddr1_int, 2), '0%dX' % hexdigits)
    data["params"]["hit1"] = "false"
    data["params"]["miss1"] = "true"

    data["correct_answers"]["addr2"] = format(int(rndAddr2_int, 2), '0%dX' % hexdigits)
    data["params"]["hit2"] = "false"
    data["params"]["miss2"] = "true"

    data["correct_answers"]["addr3"] = format(int(rndAddr3_int, 2), '0%dX' % hexdigits)
    data["params"]["hit3"] = "true"
    data["params"]["miss3"] = "false"

    data["correct_answers"]["addr4"] = format(int(rndAddr3_int, 2), '0%dX' % hexdigits)
    data["params"]["hit4"] = "true"
    data["params"]["miss4"] = "false"

    data["correct_answers"]["addr5"] = format(int(rndAddr1_int, 2) + 4, '0%dX' % hexdigits)
    data["params"]["hit5"] = "true"
    data["params"]["miss5"] = "false"

    data["correct_answers"]["addr6"] = format(int(rndAddr2_int, 2) + 1080*4, '0%dX' % hexdigits)
    data["params"]["hit6"] = "false"
    data["params"]["miss6"] = "true"

    if size >= 1024:
        data["params"]["size"] = str(size//1024) + "KB"
    else:
        data["params"]["size"] = str(size) + "B"
    data["params"]["asso"] = asso
    if bsize >= 1024:
        data["params"]["bsize"] = str(bsize//1024) + "KB"
    else:
        data["params"]["bsize"] = str(bsize) + "B"
    data["params"]["code"] = c_code
    data["params"]["addrbits"] = addrbits
    for name in addresses:
        data["params"]["addr" + name] = addresses[name]

    data["correct_answers"]["num_accessesA"] = 1080 ** 3
    data["correct_answers"]["num_missesA"] = 1080**3 * 0.25

    data["correct_answers"]["num_accessesB"] = 1080 ** 3
    data["correct_answers"]["num_missesB"] = 1080**3

    data["correct_answers"]["num_accessesC"] = 2 * 1080 ** 3
    data["correct_answers"]["num_missesC"] = math.ceil(1080 * 1080 / 4)


    # TILING

    c_code_new = '''
#define N %d
%s A[N * N], B[N * N], C[N * N]; // %s is %dB
int TILE_SIZE = %d;

for (int i = 0; i < N; i += TILE_SIZE) {
    for (int j = 0; j < N; j += TILE_SIZE) {
        for (int k = 0; k < N; k += TILE_SIZE) {
            for (int i1 = i; i1 < i + TILE_SIZE; i1++) {
                for (int j1 = j; j1 < j + TILE_SIZE; j1++) {
                    for (int k1 = k; k1 < k + TILE_SIZE; k1++) {
                        C[i1*N + j1] += A[i1*N + k1] * B[k1*N + j1];
                    }
                }
            }
        }
    }
}''' % (N, data_type, data_type, typeSize, TILE_SIZE)

    data["params"]["c_code_new"] = c_code_new

    data["correct_answers"]["new_num_misses"] = 48
    data["correct_answers"]["new_num_misses1"] = 118098000


def grade(data):
    final_score = 0

    ## Part A:
    data ,score = scoreAddressSequence_basic(data, 7)
    final_score = final_score + (score / 7) * 0.2

    ## Part B:
    accesses = data["submitted_answers"]["num_accessesA"]
    correct_accesses = data["correct_answers"]["num_accessesA"]

    score = scoreAccessesAndMissesPart_basic(accesses, correct_accesses)
    final_score = final_score + score * (0.5 / 9)

    misses = data["submitted_answers"]["num_missesA"]
    correct_misses = data["correct_answers"]["num_missesA"]

    score = scoreAccessesAndMissesPart_basic(misses, correct_misses)
    final_score = final_score + score * (0.5 * 2 / 9)

    accesses = data["submitted_answers"]["num_accessesB"]
    correct_accesses = data["correct_answers"]["num_accessesB"]

    score = scoreAccessesAndMissesPart_basic(accesses, correct_accesses)
    final_score = final_score + score * (0.5 / 9)

    misses = data["submitted_answers"]["num_missesB"]
    correct_misses = data["correct_answers"]["num_missesB"]

    score = scoreAccessesAndMissesPart_basic(misses, correct_misses)
    final_score = final_score + score * (0.5 * 2 / 9)

    accesses = data["submitted_answers"]["num_accessesC"]
    correct_accesses = data["correct_answers"]["num_accessesC"]

    score = scoreAccessesAndMissesPart_basic(accesses, correct_accesses)
    final_score = final_score + score * (0.5 / 9)

    misses = data["submitted_answers"]["num_missesC"]
    correct_misses = data["correct_answers"]["num_missesC"]

    score = scoreAccessesAndMissesPart_basic(misses, correct_misses)
    final_score = final_score + score * (0.5 * 2 / 9)

    ## Part C:
    misses = data["submitted_answers"]["new_num_misses"]
    correct_misses = data["correct_answers"]["new_num_misses"]

    score = scoreAccessesAndMissesPart_basic(misses, correct_misses)
    final_score = final_score + score * 0.2

    ## Part D
    misses = data["submitted_answers"]["new_num_misses1"]
    correct_misses = data["correct_answers"]["new_num_misses1"]

    score = scoreAccessesAndMissesPart_basic(misses, correct_misses)
    final_score = final_score + score * 0.1
    
    ## floating point issue: apparently an all-correct submission only gets 99.99
    if final_score < 1 and final_score > 0.99:
        final_score = 1

    data["score"] = final_score
    return data
