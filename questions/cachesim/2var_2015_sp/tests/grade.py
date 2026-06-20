import sys
from analyser import Analyser, ArrayWrapper
from utility_functions import getTypeSize, scoreAccessesAndMissesPart, scoreAddressSequence, printAddressSequence
from cachesim import CacheConfig, extract_index, extract_block_offset, extract_tag
from random import sample, randint, choice, seed
from math import log2, floor, sqrt
import re

def generate(data):
    generator_seed = data['params']['generator_seed']
    seed(generator_seed)
####################################################################################
# CACHE CONFIGURATION
    asso = 1        # Direct mapped
    length = sample((3, 6, 12), 1)[0]
    type = choice(('int', 'double', 'float', 'long long', 'short', 'char'))
    typeSize = getTypeSize(type)
    size = 2**floor(log2(length * 1024 * 2 * typeSize))
    bsize = 2**randint(4, 6)    # Block size, ranged from 16B to 64B
    hexdigits = 8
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
    indexBits = _random_bits_(numIndexBits) # should we make it 0
    # indexBits = '0' * numIndexBits # should we make it 0
    # make sure the offset is divisible by 8 and every address has the same offset
    offsetBits = '0' * numOffsetBits
    # randomly generate tag bits to produce addresses
    # we must make sure three addresses have the the offset bits
    tagBits = _random_bits_(numTagBits)
    rndAddr1 = tagBits + indexBits + offsetBits
    rndAddr1 = '0x' + format(int(rndAddr1, 2), '0%dX' % hexdigits)
    # Array B starts after Array A
    intAddressA = int(rndAddr1, 16)
    intAddressB = intAddressA + length * 1024 * typeSize
    rndAddr2 = '0x' + hex(intAddressB).upper()[2:]
    if len(rndAddr2) < len(rndAddr1):
        # print(rndAddr2, intAddressB)
        rndAddr2 = '0x' + '0' * (len(rndAddr1) - len(rndAddr2)) + rndAddr2[2:]
    # print(rndAddr1, intAddressA)
    # print(rndAddr2, intAddressB)

    # The beginning addresses for arrays
    # !! MODIFY THE VARIABLE NAMES IF CHANGING C CODE !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    # tagBits = _random_bits_(numTagBits)
    # rndAddr2 = tagBits + indexBits + offsetBits
    # rndAddr2 = '0x' + format(int(rndAddr2, 2), '0%dX' % hexdigits)

    addresses = {"A": rndAddr1,
                 "B": rndAddr2}
####################################################################################
# C CODE
    c_code = '''
#define LENGTH %d
%s A[LENGTH], B[LENGTH];
%s sum;

for (int i = 0 ; i < 4 ; i++) {        // outermost loop
    for (int j = 0 ; j < LENGTH ; j++) {
        sum += A[j];
    }

    for (int k = 0 ; k < LENGTH ; k++) {
        sum += B[k];
    }
}''' % (length * 1024, type, type)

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
####################################################################################
    analyser = Analyser(size, bsize, asso, addrbits)
    # run the given C code till it halts
    itr = 1
    _c_code = c_code.replace("for (int i = 0 ; i < 4 ; i++)", "for (int i = 0 ; i < %d ; i++)" % itr)
    # print(addresses)
    # exit()
    analyser.reset()
    varList = analyser.runcode(_c_code, addresses)
    # get back the log
    answer = analyser.get_log()
    # get the correct answers for first several accesses in part (a)
    for i in range(3):
        data["correct_answers"]["addr" + str(i)] = format(answer[i]['address'], '0%dX' % hexdigits)
        data["params"]["hit" + str(i)] = "true" if answer[i]['hit'] else "false"
        data["params"]["miss" + str(i)] = "false" if answer[i]['hit'] else "true"
    # generate options for part B

    for array in varList:
        # get the current array name
        name = array.get_varname()
        # get dimensions of the array
        dim = array.get_dimensions()
        # use the last dimension as rng
        rng = dim[-1]
        # generate four indices ranged from 0 to rng
        indices = sample(range(rng), 4)
        # valid flag to make sure there must be at least a correct answer
        flag = False
        # give the correct answer for each index
        for i, index in enumerate(indices):
            # fill in the placeholder of indices in part(b)
            data["params"]["index"+name+str(i)] = str(index)
            # generate index list
            # used to deal with two-dim arrays and one-dim arrays and separately
            # !! MODIFY HERE IF CHANGING C CODE !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            idxList = [0, index] if len(dim) == 2 else [index]
            # check whether the element at given index is in cache or not
            isInCache = array.check_element_in_cache(idxList)
            # fill in the placeholder of the correct answers in part(b)
            data["params"]["checkbox"+name+ str(i)] = 'true' if isInCache else 'false'
            # update flag
            flag = flag or isInCache
        # check whether there is no answer
        data["params"]["checkbox"+name+"NA"] = "true" if not flag else "false"

    # get total number of accesses and misses for testing purposes
    data["correct_answers"]["num_accesses"] = analyser.get_num_accesses()
    data["correct_answers"]["num_misses"] = analyser.get_num_misses()
    partCmisses = data["correct_answers"]["num_misses"]
####################################################################################
# PART D
    # run the given C code till it halts
    analyser.reset()

    _c_code = c_code.replace("for (int i = 0 ; i < 4 ; i++)", "for (int i = 0 ; i < 2 ; i++)")
    analyser.runcode(_c_code, addresses)

    data["correct_answers"]["num_missesD"] = analyser.get_num_misses() - partCmisses
####################################################################################
# PART E
    # run the given C code till it halts
    asso = int(size / bsize)
    analyser = Analyser(size, bsize, asso, addrbits)
    # reset analyser for re-running code
    analyser.reset()
    # re-run the modified code
    itr = 1
    _c_code = c_code.replace("for (int i = 0 ; i < 4 ; i++)", "for (int i = 0 ; i < %d ; i ++)" % (itr))
    analyser.runcode(_c_code, addresses)
    partE1misses = analyser.get_num_misses()

    analyser.reset()
    itr = 2
    _c_code = c_code.replace("for (int i = 0 ; i < 4 ; i++)", "for (int i = 0 ; i < %d ; i ++)" % (itr))
    analyser.runcode(_c_code, addresses)
    data["correct_answers"]["num_missesE"] = analyser.get_num_misses() - partE1misses
####################################################################################
    return data


def grade(data):
    final_score = 0
    message = ''

    ## Part A:
    message = message + 'Part A:\n'
    score, message = scoreAddressSequence(data, 3, message);
    final_score = final_score + (score / 3) * 0.1


    ## Part B:
    message = message + 'Part B:\n'
    score = 0
    checkbox = data["submitted_answers"]["checkboxA"]
    if isinstance(checkbox, str):
        checkbox = [checkbox]

    for option in [['0','a'], ['1','b'], ['2','c'], ['3','d'], ['NA','e'],]:
        if option[1] in checkbox:
            if data["params"]["checkbox"+"A"+ option[0]] == 'true':
                score = score + 0.5
        else: # option is not selected
            if data["params"]["checkbox"+"A"+ option[0]] == 'false':
                score = score + 0.5

    checkbox = data["submitted_answers"]["checkboxB"]
    if isinstance(checkbox, str):
        checkbox = [checkbox]

    for option in [['0','a'], ['1','b'], ['2','c'], ['3','d'], ['NA','e'],]:
        if option[1] in checkbox:
            if data["params"]["checkbox"+"B"+ option[0]] == 'true':
                score = score + 0.5
        else: # option is not selected
            if data["params"]["checkbox"+"B"+ option[0]] == 'false':
                score = score + 0.5

    score = score / 5
    message = message + 'score = ' + str(score * 0.2) + '\n'
    final_score = final_score + score * 0.2

    ## Part C:
    message = message + '\n\nPart C:\n'

    accesses = data["submitted_answers"]["num_accesses"]
    correct_accesses = data["correct_answers"]["num_accesses"]

    score, message = scoreAccessesAndMissesPart(accesses, correct_accesses, message, 'Num of Accesses')
    final_score = final_score + score * (0.5 / 3)

    misses = data["submitted_answers"]["num_misses"]
    correct_misses = data["correct_answers"]["num_misses"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Num of Misses')
    final_score = final_score + score * (0.5 * 2/ 3)

    ## Part D
    message = message + '\n\nPart D:\n'

    misses = data["submitted_answers"]["num_missesD"]
    correct_misses = data["correct_answers"]["num_missesD"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Num of Misses for D')
    final_score = final_score + score * 0.1

    ## Part E
    message = message + '\n\nPart E:\n'

    misses = data["submitted_answers"]["num_missesE"]
    correct_misses = data["correct_answers"]["num_missesE"]

    score, message = scoreAccessesAndMissesPart(misses, correct_misses, message, 'Num of Misses for E')
    final_score = final_score + score * 0.1

    data["score"] = final_score


    # Solution Printing
    message += '\n\n____________________________________________________________________________________\n'
    message += 'Solution (This section of feedback will only appear on Practice Exam):\n\n'

    ## Part A:
    message += 'Part A:\n'
    message = printAddressSequence(data, 3, message)

    ## Part B:
    message += 'Part B:\n'
    checkbox = data["submitted_answers"]["checkboxA"]
    if isinstance(checkbox, str):
        checkbox = [checkbox]

    message += 'Array A : ' + str(checkbox) + '\n'
    
    checkbox = data["submitted_answers"]["checkboxB"]
    if isinstance(checkbox, str):
        checkbox = [checkbox]

    message += 'Array B : ' + str(checkbox) + '\n'
    
    
    
    
    

    ## Part C:
    message += '\n\nPart C:\n'
    correct_accesses = data["correct_answers"]["num_accesses"]
    message += 'Num of Accesses: ' + str(correct_accesses) + '\n'

    correct_misses = data["correct_answers"]["num_misses"]
    message += 'Num of Misses: ' + str(correct_misses) + '\n'

    ## Part D
    message += '\n\nPart D:\n'
    correct_misses = data["correct_answers"]["num_missesD"]
    message += 'Num of Misses for D: ' + str(correct_misses) + '\n'

    ## Part E
    message += '\n\nPart E:\n'
    correct_misses = data["correct_answers"]["num_missesE"]
    message += 'Num of Misses for E: ' + str(correct_misses) + '\n'

    return message
