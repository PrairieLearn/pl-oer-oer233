from random import randint, sample
import re

def generate(data):
    offset = randint(4,9);
    index = randint(4,10);
    log2_assoc = randint(0,4);

    numsets = 2**index
    blocksize = 2**offset
    associativity = 2**log2_assoc
    numblocks = numsets * associativity;
    cachesize = numblocks * blocksize;

    if associativity == 1:
        assoc_str = 'direct-mapped '
    else:
        assoc_str = str(associativity) + '-way set-associative ';

    size_str = str(cachesize) + 'B ';
    if (cachesize >= 1024):
        size_str = str(int(cachesize/1024)) + 'KB '
    if (cachesize >= (1024 * 1024)):
        size_str = str(int(cachesize/(1024 * 1024))) + 'MB '

    problems = [
            { 'prompt': 'Given a ' + assoc_str + ' cache with ' + str(numsets) + ' sets of blocks of ' + str(blocksize) + ' bytes, how much data does the cache hold (in bytes)?', 'answer': str(cachesize), 'explanation': 'Cache Size = Associativity * Num Sets * Block Size'},
            { 'prompt': 'Given a fully-associative cache with ' + str(numblocks) + ' blocks of ' + str(blocksize) + ' bytes, how much data does the cache hold (in bytes)?', 'answer': str(cachesize), 'explanation': 'Cache Size = Num Blocks * Block Size'},
            { 'prompt': 'Given a ' + assoc_str + ' cache with ' + str(numblocks) + ' blocks of ' + str(blocksize) + ' bytes, how much data does the cache hold (in bytes)?', 'answer': str(cachesize), 'explanation': 'Cache Size = Num Blocks * Block Size'},

            { 'prompt': 'Given a fully-associative ' + size_str + ' cache with blocks of ' + str(blocksize) + ' bytes, how many cache blocks does the cache have?', 'answer': str(numblocks), 'explanation': 'Num Blocks = Cache Size / Block Size'},
            { 'prompt': 'Given a ' + assoc_str + ' ' + size_str + ' cache with blocks of ' + str(blocksize) + ' bytes, how many cache blocks does the cache have?', 'answer': str(numblocks), 'explanation': 'Num Blocks = Cache Size / Block Size'},
            { 'prompt': 'Given a ' + assoc_str + ' cache with ' + str(numsets) + ' sets of blocks of ' + str(blocksize) + ' bytes, how many cache blocks does the cache have?', 'answer': str(numblocks), 'explanation': 'Num Blocks = Associativity * Num Sets'},

            { 'prompt': 'Given a ' + assoc_str + ' ' + size_str + ' cache with blocks of ' + str(blocksize) + ' bytes, how many sets does the cache have?', 'answer': str(numsets), 'explanation': 'Num Sets = (Cache Size / Block Size) / Associativity'},
            { 'prompt': 'Given a ' + assoc_str + ' cache with ' + str(numblocks) + ' blocks of ' + str(blocksize) + ' bytes, how many sets does the cache have?', 'answer': str(numsets), 'explanation': 'Num Sets = Num Blocks / Associativity'},
            { 'prompt': 'Given a fully-associative cache with ' + str(numblocks) + ' blocks of ' + str(blocksize) + ' bytes, how many sets does the cache have?', 'answer': '1', 'explanation': 'A fully associativity cache has one set.'},

            { 'prompt': 'Given a fully-associative ' + size_str + ' cache with ' + str(numblocks) + ' blocks, how big are the cache blocks (in bytes)?', 'answer': str(blocksize), 'explanation': 'Block Size = Cache Size / Num Blocks'},
            { 'prompt': 'Given a ' + assoc_str + ' ' + size_str + 'cache with ' + str(numsets) + ' sets, how big are the cache blocks (in bytes)?', 'answer': str(blocksize), 'explanation': 'Block Size = Cache Size / (Associativity * Num Sets)'},
            { 'prompt': 'Given a ' + assoc_str + ' ' + size_str + ' cache with ' + str(numblocks) + ' blocks, how big are the cache blocks (in bytes)?', 'answer': str(blocksize), 'explanation': 'Block Size = Cache Size / Num Blocks'},

            { 'prompt': 'Given a fully-associative ' + size_str + ' cache with ' + str(numblocks) + ' blocks of ' + str(blocksize) + ' bytes each, how many blocks are in each set?', 'answer': str(numblocks), 'explanation': 'Set Size = Num Blocks (a fully-associative cache has 1 set.)'},
            { 'prompt': 'Given a ' + size_str + ' cache with ' + str(numsets) + ' sets of blocks of ' + str(blocksize) + ' bytes each, what is the associativity of the cache?', 'answer': str(associativity), 'explanation': 'Associativity = (Cache Size / Block Size) / Num Sets'},
            { 'prompt': 'Given a ' + size_str + ' cache with ' + str(numblocks) + ' blocks organized into ' + str(numsets) + ' sets of blocks of ' + str(blocksize) + ' bytes each, what is the associativity of the cache?', 'answer': str(associativity), 'explanation': 'Associativity = Num Blocks / Num Sets'},
            { 'prompt': 'Given a ' + size_str + ' cache with ' + str(numblocks) + ' blocks, where the blocks are grouped into sets of size ' + str(associativity) + ' and the blocks are ' + str(blocksize) + ' bytes each, what is the associativity of the cache?', 'answer': str(associativity), 'explanation': 'Associativity = number of blocks in each set (i.e., the set size)'},
        ];

    problem = sample(problems, 1)[0];

    data['params']['description'] = problem['prompt']
    data['correct_answers']['answer'] = problem['answer']
    data['params']['explanation'] = problem['explanation']

def grade(data):
    lowerAnswer = data['submitted_answers']['answer'].lower();

    multiplier = 1
    if (lowerAnswer.find('m') != -1):
        multiplier = 1024*1024
    elif (lowerAnswer.find('k') != -1):
        multiplier = 1024
    else:
        multiplier = 1

    filtered_answer = re.sub("\D", '', lowerAnswer)
    if filtered_answer != '':
        answer = int(filtered_answer) * multiplier
    else:
        answer = 1 * multiplier

    score = 0
    if data['correct_answers']['answer'] == str(answer):
        score = 1
        data['partial_scores']['answer'] = {'score': 1, 'weight': 1}
        
    data['score'] = score

def parse(data):
    if data['submitted_answers']['answer'] != None:
        lowerAnswer = data['submitted_answers']['answer'].lower();
    else:
        return
    for i in range(len(lowerAnswer)):
        if not (lowerAnswer[i] == '0' or lowerAnswer[i] == '1' or \
            lowerAnswer[i] == '2' or lowerAnswer[i] == '3' or \
            lowerAnswer[i] == '4' or lowerAnswer[i] == '5' or \
            lowerAnswer[i] == '6' or lowerAnswer[i] == '7' or \
            lowerAnswer[i] == '8' or lowerAnswer[i] == '9' or \
            lowerAnswer[i] == 'k' or lowerAnswer[i] == 'm'):
            data['format_errors']['answer'] = "Answer should include only the characters 0-9, k, and m"
            return
