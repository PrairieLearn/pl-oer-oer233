import random

def generate(data):

    address_bits = random.randint(3, 6)
    num_regs = 2 ** address_bits
    reg_width = 2 ** random.randint(3, 6)
    num_write_ports = random.randint(1, 4)
    num_read_ports = random.randint(2, 4)
    reg_num = random.randint(0, num_regs-1)

    preamble = f'Given a 2<sup>{address_bits}</sup>x{reg_width} register file, '
    PROMPTS = [
        {
            'text': 'how many registers are in the register file',
            'ans': str(num_regs),
            'feedback': f'The number of registers is 2<sup>{address_bits}</sup> = {num_regs}.'
        },
        {
            'text': 'how many address bits does the register file use for its read ports?',
            'ans': str(address_bits),
            'feedback': f'The address bits are the k bits that index the registers. k is the exponent in 2<sup>{address_bits}</sup>.'
        },
        {
            'text': 'how many address bits does the register file use for its write ports?',
            'ans': str(address_bits),
            'feedback': f'The address bits are the k bits that index the registers. k is the exponent in 2<sup>{address_bits}</sup>.'
        },
        {
            'text': 'how many bits are stored in each register?',
            'ans': str(reg_width),
            'feedback': f'Each register stores N bits, N is the second number in the register file dimensions.'
        },
        {
            'text': 'how many data bits does the register file use for its read ports?',
            'ans': str(reg_width),
            'feedback': f'Each register stores N bits, N is the second number in the register file dimensions. The bits stored in the registers is what comes out of the read port.'
        },
        {
            'text': f'If we try to access R[{reg_num}], what would the address be in binary (must have the correct number of bits)?',
            'ans': format(reg_num, f'0{address_bits}b'),
            'feedback': f'Since there are {address_bits} address bits, we need to encode {reg_num} as a {address_bits}-bit unsigned binary number.'
        }
    ]

    prompt = random.choice(PROMPTS)

    data['params']['prompt'] = preamble + prompt['text']
    data['params']['feedback'] = prompt['feedback']    
    data['correct_answers']['ans'] = prompt['ans']