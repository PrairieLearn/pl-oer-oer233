import random

powers_of_two_names = ['one', 'two', 'four', 'eight', 'sixteen', 'thirty two', 'sixty four']
number_words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven']

def generate(data):

    log_num_regs = random.randint(3, 6)
    num_regs = 2 ** log_num_regs
    log_reg_width = random.randint(3, 6)
    reg_width = 2 ** log_reg_width
    num_write_ports = random.randint(1, 4)
    num_read_ports = random.randint(2, 4)

    data['params']['numWritePorts'] = number_words[num_write_ports]
    data['params']['logNumRegs'] = log_num_regs
    data['params']['numRegs'] = powers_of_two_names[log_num_regs]
    data['params']['numReadPorts'] = number_words[num_read_ports]
    data['params']['regWidth'] = reg_width

    data['correct_answers']['numDecoders'] = str(num_write_ports)
    data['correct_answers']['decoderFrom'] = str(log_num_regs)
    data['correct_answers']['decoderTo'] = str(num_regs)
    data['correct_answers']['numMuxes'] = str(num_read_ports)
    data['correct_answers']['regWidth'] = str(reg_width)
    data['correct_answers']['muxFrom'] = str(num_regs)
    data['correct_answers']['muxTo'] = str(1)
    
