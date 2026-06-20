from __future__ import division
import json
from random import randint, choice
import re
import os
import re
import random
import file_paths
import proxy

def encodeMessage(message, length):
    bitmessage = []
    encoded_message = []

    for i in range(length):
        bitmessage.append(dec_to_8_bit_unsigned_binary(message[i]))

    for i in range((length)//8):
        bitmessage[i*8:i*8+8] = encode8Message(bitmessage[i*8:i*8+8][:])

    for i in range(length):
        encoded_message.append(binary_to_decimal(bitmessage[i][:]))

    return encoded_message

def encode8Message(message):
    result = [ ['0']*8 for i in range(8)]

    for i in range(8):
        for j in range(8):
            result[7-j][7-i] = message[i][j]

    return result

def dec_to_8_bit_unsigned_binary(x):
    out = []
    for i in range(7, -1, -1):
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

def read_words(words_path):
    with open(words_path) as f:
        return [word.strip() for word in list(f)]

def words_to_numbers(words):
    """Take a list of words, join them with spaces, and convert into array of ints"""
    return [ord(c) for c in "".join(words)] + [0]

def numberstring_to_string(numbers_string):
    """Take a space separated string of numbers, convert into a readable string"""
    return "".join([chr(int(i)) if int(i) else "" for i in numbers_string.split(" ")])

def length_padding(plain_numbers):
    length = len(plain_numbers)
    if length % 8 != 0:
        for ii in range (8 - len(plain_numbers) % 8):
            length += 1
            plain_numbers.append(0)

    return plain_numbers, length

def generate(data):

    tests = []

    words = read_words("./clientFilesQuestion/words.txt")

    length = 1

    plain_words = random.sample(words, length) if length > 1 else ["".join(random.sample("abcdefghijklmnopqrstuvwxyz", 7))]
    plaintext = " ".join(plain_words)
    plain_numbers = words_to_numbers(plaintext)
    plain_numbers, length = length_padding(plain_numbers)
    encoded_numbers = encodeMessage(plain_numbers, length)
    data['params']['test0'] = plaintext
    data['params']['in0'] = encoded_numbers
    data['params']['out0'] = plain_numbers
    data['params']['length0'] = length

    length = 3

    plain_words = random.sample(words, length) if length > 1 else ["".join(random.sample("abcdefghijklmnopqrstuvwxyz", 7))]
    plaintext = " ".join(plain_words)
    plain_numbers = words_to_numbers(plaintext)
    plain_numbers, length = length_padding(plain_numbers)
    encoded_numbers = encodeMessage(plain_numbers, length)
    recovered_numbers = encodeMessage(encoded_numbers, length)

    data['params']['test1'] = plaintext
    data['params']['in1'] = encoded_numbers
    data['params']['out1'] = plain_numbers
    data['params']['length1'] = length

    length = 5

    plain_words = random.sample(words, length) if length > 1 else ["".join(random.sample("abcdefghijklmnopqrstuvwxyz", 7))]
    plaintext = " ".join(plain_words)
    plain_numbers = words_to_numbers(plaintext)
    plain_numbers, length = length_padding(plain_numbers)
    encoded_numbers = encodeMessage(plain_numbers, length)
    recovered_numbers = encodeMessage(encoded_numbers, length)

    data['params']['test2'] = plaintext
    data['params']['in2'] = encoded_numbers
    data['params']['out2'] = plain_numbers
    data['params']['length2'] = length

    length = 50

    plain_words = random.sample(words, length) if length > 1 else ["".join(random.sample("abcdefghijklmnopqrstuvwxyz", 7))]
    plaintext = " ".join(plain_words)
    plain_numbers = words_to_numbers(plaintext)
    plain_numbers, length = length_padding(plain_numbers)
    encoded_numbers = encodeMessage(plain_numbers, length)
    recovered_numbers = encodeMessage(encoded_numbers, length)

    data['params']['test3'] = plaintext
    data['params']['in3'] = encoded_numbers
    data['params']['out3'] = plain_numbers
    data['params']['length3'] = length


    '''
    plaintext = 'Hello World!'
    print(plaintext)
    plain_numbers = words_to_numbers(plaintext)
    plain_numbers, length = length_padding(plain_numbers)
    encoded_numbers = encodeMessage(plain_numbers, length)
    print(encoded_numbers)

    test = {}
    test['input'] = []
    test['output'] = plain_numbers
    test['input'].append(plain_numbers)
    test['input'].append(length)
    tests.append(test)
    '''

    # data['params']['tests'] = tests
    data['params']['code_sub'] = open('./tests/question.cpp').read()

    return data
