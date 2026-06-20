from random import randint
from math import floor

# referenced from questions/conversion/server.js

def get_hex(dec_value, bin_length):
    '''
    determine hexadecimal value and its length given a decimal value to convert from
    '''
    hex_length = (bin_length + 3) // 4
    hex_value = hex(dec_value)[2:]

    while hex_length > len(hex_value):
        hex_value = '0' + hex_value

    return hex_length, hex_value

def get_bin(dec_value, bin_length, rep_type):
    '''
    determine binary value and its length given a decimal value to convert from
    '''
    bin_value = bin(dec_value)[2:]

    # fill the most significant bits if needed
    while bin_length > len(bin_value):
        if rep_type == 'UnsB' or dec_value >= 0:
            bin_value = '0' + bin_value
        else:
            bin_value = '1' + bin_value

    return bin_value

def gen_conversion_question(base_length, convert_from, convert_to):
    '''
    generate a random number for the converstion question
    then generate the representations for the question
    returns the values and lengths of the question form and the correct answer
    '''

    length = base_length + randint(-1,1)
    max_num = 2 ** length
    half_max = max_num // 2

    gen_value = randint(0, max_num - 1)

    # bias two's complement numbers to be negative 3/4 of the time
    if (convert_from == 'TC' or convert_to == 'TC') and (gen_value < half_max and randint(0,1)):
        gen_value += half_max

    bin_val = get_bin(gen_value, length, 'TC' if convert_from == 'TC' or convert_to == 'TC' else 'UnsB')
    hex_length, hex_val = get_hex(gen_value, length)

    twos_comp_value = gen_value - max_num if gen_value >= floor(half_max) else gen_value
    if convert_from == 'TC' or convert_to == 'TC':
        gen_value = twos_comp_value

    values = {
        'UnsB': bin_val,
        'TC': bin_val,
        'Hex': hex_val,
        'Dec': str(gen_value)
    }
    lengths = {
        'UnsB': length,
        'TC': length,
        'Hex': hex_length,
        'Dec': 0
    }

    return values[convert_from], values[convert_to], lengths[convert_from], lengths[convert_to]
