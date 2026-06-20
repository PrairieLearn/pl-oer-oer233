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
    bit_number = randint(0,31)
    data['params']['bit'] = bit_number
    data['params']['code_sub'] = open('./tests/question.cpp').read()

    # Generating 5 tests
    tests = []
    for i in range(5):
        test = {}
        test['test args'] = []
        input1 = randint(0, 2000000000)
        test['test args'].append(str(input1))

        bit_array = dec_to_32_bit_unsigned_binary(input1)
        test['grading args'] = [str(bit_array[-(bit_number + 1)])]
        tests.append(test)

    data['params']['tests'] = {
        "student files": ["submission.cpp"],
        "other files" : ["main.cpp"],
        "grading function" : "grade",
        "points": 1,
        "tests": tests
    }

    return data
