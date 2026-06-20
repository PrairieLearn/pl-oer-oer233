from binaryAddition import *

def generate(data):
    # set these values!
    num_bits = 6 # number of bits
    binary_type = "two's complement" # 'unsigned' or "two's complement"
    operation = 'subtraction' # 'addition' or 'subtraction'
    video_hash = 'K7YOsZA-6XI' # youtube video hash

    # generate the question code, do not need to edit below this :)
    a, b, c, a_binary, b_binary, c_binary, overflow, num_encodings = get_binary_addition_problem(binary_type, num_bits, operation)
    
    data['params']['a'] = a_binary
    data['params']['b'] = b_binary
    data['params']['c'] = c_binary

    data['params']['num_bits'] = num_bits
    data['params']['binary_type'] = binary_type
    data['params']['operation'] = operation
    data['params']['operator'] = '+' if operation == 'addition' else '-'

    data['params']['yes_overflow'] = overflow
    data['params']['no_overflow'] = not overflow

    data['correct_answers']['a'] = a
    data['correct_answers']['b'] = b
    data['correct_answers']['c'] = c
    data['correct_answers']['c_binary'] = c_binary
    data['correct_answers']['overflow'] = 'with overflow' if overflow else 'without overflow'

    data['correct_answers']['num_encodings'] = num_encodings

    data['params']['video_hash'] = video_hash