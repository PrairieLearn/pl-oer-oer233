from random import randint

def generate(data):
    # directly translated from javascript to python
    # from questions/zeroExtend/server.js

    # set question parameters
    video_hash = 'elhoXgUY22Y'
    operation = 'sign'
    bit_type = 'two\'s complement'

    min_length = 4
    max_length = 7

    # calculated question parameters
    in_length = randint(min_length, max_length)
    num_sign_extend_bits = randint(2, 6)

    out_length = in_length + num_sign_extend_bits

    max_num = 2 ** in_length - 1

    generated_value = randint(0, max_num)
    binary_value = bin(generated_value)[2:]

    # extending the binary version as needed
    binary_value = ('0' * (in_length - len(binary_value))) + binary_value

    # zero / sign extension to get result
    if operation == 'zero':
        sign_extended_binary = ('0' * (out_length - in_length)) + binary_value
    else:
        sign_extended_binary = (binary_value[0] * (out_length - in_length)) + binary_value

    data['params']['video'] = video_hash
    data['params']['op'] = operation
    data['params']['typer'] = bit_type
    data['params']['inLength'] = in_length
    data['params']['qValue'] = binary_value
    data['params']['outLength'] = out_length

    data['correct_answers']['extended'] = sign_extended_binary

    return data