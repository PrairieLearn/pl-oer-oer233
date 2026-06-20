from random import randint
from math import ceil, log2

# from collections import defaultdict

def convertToBinary(x, bits):
    binaryString = ''
    for i in range(bits-1, -1, -1):
        num = 2**i
        if x >= num:
            binaryString = binaryString + '1'
            x = x - num
        else:
            binaryString = binaryString + '0'
    return binaryString

def generate(data):
    M = randint(4, 64)
    N = randint(4, 64)
    dataTypeBits = randint(0,3)
    r = randint(0, M-1)
    c = randint(0, N-1)

    MBits = ceil(log2(M))
    NBits = ceil(log2(N))

    if dataTypeBits == 0:
        dataType = 'char'
    elif dataTypeBits == 1:
        dataType = 'short'
    elif dataTypeBits == 2:
        dataType = 'int'
    else:
        dataType = 'double'

    answer = (convertToBinary(r , MBits)
              + convertToBinary(c , NBits)
#              + convertToBinary(0,dataTypeBits)
             )

    data['params']['M'] = M
    data['params']['N'] = N
    data['params']['binary'] = answer
#    data['params']['dataType'] = dataType

    data['correct_answers']['r'] = r
    data['correct_answers']['c'] = c

#     print('M = ', data['params']['M'])
#     print('N = ', data['params']['N'])
#     print('r = ', data['params']['r'])
#     print('c = ', data['params']['c'])
#     print('Datatype = ', data['params']['dataType'])
#     print('answer : ', data['correct_answers']['answer'])


# generate(defaultdict(dict))
