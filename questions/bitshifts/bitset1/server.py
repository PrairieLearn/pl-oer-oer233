import json
from random import randint, choice

def dec_to_32_bit_unsigned_binary(x):
    out = []
    for i in range(31, -1, -1):
        place_value = 2**i
        if x >= place_value:
            out.append('1')
            x = x - place_value
        else:
            out.append('0')
    return out

def binary_to_decimal(x):
    out = 0
    for i in range(len(x)):
        place_value = 2**(len(x) - 1 - i)
        out = out + int(x[i]) * place_value
    return out

def generate(data):
    data['params']['code_sub'] = open('./tests/question.cpp').read()

    # Generating 5 tests
    tests = []

    ## start with 0 change 1 bit to 1
    test = {}
    test['test args'] = []
    z = 0
    position = randint(0,31)
    value = 1
    test['test args'].append(str(z))
    test['test args'].append(str(position))
    test['test args'].append(str(value))

    bit_array = dec_to_32_bit_unsigned_binary(z)
    bit_array[-(position + 1)] = value
    test['grading args'] = [str(binary_to_decimal(bit_array))]
    tests.append(test)

    ## start with 0 change a different 1 bit to 1
    test = {}
    test['test args'] = []
    z = 0
    position = randint(0,30)
    value = 1
    test['test args'].append(str(z))
    test['test args'].append(str(position))
    test['test args'].append(str(value))

    bit_array = dec_to_32_bit_unsigned_binary(z)
    bit_array[-(position + 1)] = value
    test['grading args'] = [str(binary_to_decimal(bit_array))]
    tests.append(test)

    ## start with 0 don't change it
    test = {}
    test['test args'] = []
    z = 0
    position = randint(0,30)
    value = 0
    test['test args'].append(str(z))
    test['test args'].append(str(position))
    test['test args'].append(str(value))

    test['grading args'] = [str(z)]
    tests.append(test)

    ## do 3 truly random test cases
    for i in range(3):
        test = {}
        test['test args'] = []
        ## Choose a z that guaranteed has value 0 at desired bit position
        z = randint(0,1024)
        bit_array = dec_to_32_bit_unsigned_binary(z)
        position = randint(0,30)
        bit_array[-(position+1)] = '0'
        z = binary_to_decimal(bit_array)

        value = randint(0,1)
        test['test args'].append(str(z))
        test['test args'].append(str(position))
        test['test args'].append(str(value))

        bit_array[-(position + 1)] = value
        test['grading args'] = [str(binary_to_decimal(bit_array))]
        tests.append(test)

    data['params']['tests'] = {
        "student files": ["submission.cpp"],
        "other files" : ["main.cpp"],
        "grading function" : "grade",
        "points": 1,
        "tests": tests
    }

    return data
