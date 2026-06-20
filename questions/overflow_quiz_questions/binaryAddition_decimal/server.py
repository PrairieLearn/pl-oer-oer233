from binaryAddition import get_decimal_addition_problem
from random import choice, randint

def generate(data):
    # set these values!
    num_bits =  choice([4, 6, 8])# number of bits
    binary_type = 'unsigned' # 'unsigned' or "two's complement"
    operation = 'addition' # 'addition' or 'subtraction'
    video_hash = 'lpJZytMmtkw' # youtube video hash

    low = 0
    high = 2**num_bits - 1

    a = randint(low+2, high)  # Avoid 0 in number generation
    b_threshold = high - a
    b = randint(b_threshold + 1, high)

    a, b, c, overflow, num_encodings, intermediate_answer, low, high = get_decimal_addition_problem(num_bits, binary_type, operation, fixed = True, a = a, b = b)

    data['params']['a'] = a
    data['params']['b'] = b
    data['params']['c'] = c

    data['params']['num_bits'] = num_bits
    data['params']['binary_type'] = binary_type
    data['params']['operation'] = operation
    data['params']['operator'] = '+' if operation == 'addition' else '-'

    data['params']['yes_overflow'] = overflow
    data['params']['no_overflow'] = not overflow

    data['correct_answers']['a'] = a
    data['correct_answers']['b'] = b
    data['correct_answers']['c'] = c
    data['correct_answers']['overflow'] = 'with overflow' if overflow else 'without overflow'
    data['correct_answers']['intermediate_answer'] = intermediate_answer
    data['correct_answers']['num_encodings'] = num_encodings

    data['params']['video_hash'] = video_hash
