from math import log2, ceil
from random import randint

class cache_config:
    def __init__(self, bsize, asso, size, addressbits = 32, prefetch_delay = 32):
        self.bsize = bsize
        self.asso = asso
        self.size = size
        self.prefetch_delay = prefetch_delay
        self.offsetBits = int(log2(bsize))
        self.indexBits = int(log2(size / (bsize * asso)))
        self.tagBits = addressbits - self.indexBits - self.offsetBits
        self.hexDigits = ceil(addressbits/4)

    def getAddress(self, tag, index, offset):
        if tag == None:
            tag = randint(0, (1 << self.tagBits) - 1)
        if index == None:
            index = randint(0, (1 << self.indexBits) - 1)
        if offset == None:
            offset = randint(0, (1 << self.offsetBits) - 1)

        tag = bin(tag)[2:]
        index = bin(index)[2:]
        offset = bin(offset)[2:]

        tag = (self.tagBits - len(tag)) * '0' + tag
        index = (self.indexBits - len(index)) * '0' + index
        offset = (self.offsetBits - len(offset)) * '0' + offset

        address = hex(int('0b' + tag + index + offset, 2))[2:]
        address = '0x' + ( (self.hexDigits - len(address)) * '0' + address).upper()

        return address

    def getProperties(self):
        p = {}
        p['size'] = self.size
        p['bsize'] = self.bsize
        p['asso'] = self.asso
        p['prefetch_delay'] = self.prefetch_delay
        return p
