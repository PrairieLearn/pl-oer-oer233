import json
from random import randint, choice

def generateResult(mask_width, mask_pos, shift_direction, shift_amt, input):
    result = ['0'] * 32

    for i in range(mask_width):
        result[mask_pos + i] = input[mask_pos + i]

    if shift_direction == 'left':
        shift_amt = -shift_amt

    final_result = ['0'] * 32
    for i in range(32):
        index = i + shift_amt
        if index >= 0 and index <= 31:
            final_result[i+shift_amt] = result[i]

    return ''.join(final_result)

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
    inputArray = []
    for i in range(31,-1,-1):
        bit = 'a_' + '{' + str(i) + '}'
        inputArray.append(bit)

    mask_width = randint(4, 12);
    shift_direction = choice(['right', 'left'])
    shift_amt = randint(4, 31 - mask_width - 8)
    if shift_direction == 'right':
        mask_pos = randint(2,31 - shift_amt - mask_width - 2)
    elif shift_direction == "left":
        mask_pos = randint(shift_amt + 2, 31-2-mask_width)

    desired_pattern = generateResult(mask_width, mask_pos, shift_direction, shift_amt, inputArray)

    inputPattern = '$' + ''.join(inputArray) + '$'
    desired_pattern = '$' + desired_pattern + '$'

    data['params']['inputPattern'] = inputPattern
    data['params']['desired_pattern'] = desired_pattern
    data['params']['code_sub'] = open('./tests/question.cpp').read()

    # Generating 5 tests
    tests = []
    for i in range(5):
        test = {}
        test['test args'] = []
        test["grading args"] = []
        input1 = randint(0, 2000000000)
        test['test args'].append(str(input1))
        test["grading args"].append(str(binary_to_decimal(generateResult(mask_width, mask_pos, shift_direction, shift_amt, dec_to_32_bit_unsigned_binary(input1)))))
        tests.append(test)

    data['params']['tests'] = {
        "student files": ["submission.cpp"],
        "other files" : ["main.cpp"],
        "grading function" : "grade",
        "points": 1,
        "tests": tests
    }

    return data
