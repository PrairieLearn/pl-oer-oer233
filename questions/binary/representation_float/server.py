from random import randint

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

def binaryToHex(x):
    binaryLength = len(x)
    if (binaryLength%4) != 0:
        bits = (4 - (binaryLength%4)) + binaryLength
    else:
        bits = binaryLength

    for i in range(bits - binaryLength):
        x = '0' + x;

    hex = '0x'
    for i in range(0,bits,4):
        s = x[i:i+4]
        number = int(s[0]) * 8 + int(s[1]) * 4 + int(s[2]) * 2 + int(s[3]) * 1
        if number < 10:
            hex = hex + str(number)
        else:
            hex = hex + chr(number + 55)

    return hex

def generate(data):
    sign = str(randint(0,1))
    exponent = randint(-126,127)
    mantissa = ''
    for i in range (23):
        mantissa = mantissa + str(randint(0,1))

    exponentInBinary = convertToBinary(exponent + 127,8)
    numberInBinary = sign + exponentInBinary + mantissa
    hex = binaryToHex(numberInBinary)

    data['params']['hex'] = hex
    data['correct_answers']['exponent'] = exponent

    if sign == '0':
        data['correct_answers']['positive'] = 'true'
        data['correct_answers']['negative'] = 'false'
    else:
        data['correct_answers']['positive'] = 'false'
        data['correct_answers']['negative'] = 'true'

    # print('sign: ', sign)
    # print('exponent: ', exponent)
    # print('mantissa: ', mantissa)
    # print('numberInBinary: ', numberInBinary)
    # print('hex: ', hex)

# generate({})
