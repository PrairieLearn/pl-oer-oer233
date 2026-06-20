from random import randint, choice

def to_binary(number, num_bits):
    binary = bin(number)[2:]

    if len(binary) < num_bits:
        binary = '0' * (num_bits - len(binary)) + binary

    if len(binary) > num_bits:
        binary = binary[len(binary) - num_bits:]

    return binary

def get_binary_addition_problem(binary_type, num_bits, operation, fixed = False, a = 0, b = 0):
    '''
    Directly translated from Javascript to Python from questions/binaryAddition/server.js
    '''

    max_num = 2 ** num_bits - 1
    num_encodings = max_num + 1
    min_num = 0

    if not fixed:
        a = randint(min_num, max_num)
        b = randint(min_num, max_num)

    a_binary = to_binary(a, num_bits)
    b_binary = to_binary(b, num_bits)

    if binary_type != 'unsigned':
        max_num = max_num // 2
        min_num = -(max_num + 1)

        if a > max_num:
            a -= num_encodings
        if b > max_num:
            b -= num_encodings

    c = a + b if operation == 'addition' else a - b
    overflow = (c > max_num) or (c < min_num)

    if binary_type == 'unsigned':
        if c < min_num:
            c += num_encodings
        c_binary = to_binary(c, num_bits)

    else:
        temp = c if c > 0 else num_encodings + c
        c_binary = to_binary(temp, num_bits)

    if c > max_num:
        c -= num_encodings

    if c < min_num:
        c += num_encodings

    return a, b, c, a_binary, b_binary, c_binary, overflow, num_encodings

def get_decimal_addition_problem(num_bits, binary_type, operation, fixed = False, a = 0, b = 0):
    num_encodings = 2**num_bits

    if binary_type == 'unsigned':
        low = 0
        high = 2**num_bits - 1
    else:
        low = - (2**(num_bits - 1))
        high = (2 ** (num_bits - 1)) - 1

    if not fixed:
        if binary_type == 'unsigned':
            a = randint(low+2, high)  # Avoid 0 in number generation
            b = randint(low+2, high)
        else:
            a = choice([randint(low, -1), randint(1, high)])
            # Find a theshold beyond which we have overflow
            if a < 0:
                if operation == 'addition':
                    b_threshold = low - a
                else:
                    b_threshold = a - low
            else:
                if operation == 'addition':
                    b_threshold = high - a
                else:
                    b_threshold = a - high

            # Generate a number on each side of the threshold
            b1 = randint(low, b_threshold)
            b2 = randint(b_threshold, high)

            # Randomly choose between a number with no overflow and a number with overflow
            b = choice([b1, b2])

    if operation == 'addition':
        c = (a + b)
    elif operation == 'subtraction':
        c = (a - b)

    intermediate_answer = c

    if c > high:
        c = c - (2 ** num_bits)
    elif c < low:
        c = c + (2 ** num_bits)

    if c == intermediate_answer:
        overflow = False
    else:
        overflow = True

    return a, b, c, overflow, num_encodings, intermediate_answer, low, high
