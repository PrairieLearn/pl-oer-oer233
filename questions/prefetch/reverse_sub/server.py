import json
from random import randint
from math import log2

def generate(data):
    f = open('tests/config.json')
    config = json.load(f)
    f.close()

    data['params']['code'] = open('./question.cpp').read()
    data['params']['code_sub'] = open('./question_sub.cpp').read()
    data['params']['def'] = open('./definitions.h').read()

    if 'cache_config' in config.keys():
        bsize = config['cache_config']['bsize']
        asso = config['cache_config']['asso']
        size = config['cache_config']['size']
    else:
        bsize = 64
        asso = 2
        size = 64 * 1024

    data['params']['bsize'] = bsize

    data['params']['asso'] = asso
    if asso == 1:
        data['params']['assoName'] = 'direct-mapped'
    else:
        data['params']['assoName'] = '$' + str(asso) + '$-way set associative'

    data['params']['size'] = size
    if size >= 1024:
        data['params']['sizeName'] = str(size//1024) + 'KB'
    else:
        data['params']['sizeName'] = str(size) + 'B'

    if 'prefetch_delay' in config.keys():
        data['params']['prefetch_delay'] = config['prefetch_delay']
    else:
        data['params']['prefetch_delay'] = 32

    return data
