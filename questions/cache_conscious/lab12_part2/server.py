import json
from lab12_autograder.util import cache_config

def generate(data):
    data['params']['def'] = open('filter.h').read()
    data['params']['q1'] = open('filter.cpp').read()

    bsize = 64
    asso = 2
    size = 32*1024
    prefetch_delay = 64
    addressbits = 32

    cache = cache_config(bsize, asso, size, addressbits, prefetch_delay)
    data['params']['cache'] = cache.getProperties()

    return data
