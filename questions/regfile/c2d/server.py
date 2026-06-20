import random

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
    data['params']['numRegs'] = num_regs
    data['params']['numReadPorts'] = number_words[num_read_ports]
    data['params']['regWidth'] = reg_width
    data['params']['numRegs'] = num_regs

    # We turn these into strings so they match what pl-string-embed expects.
    data['correct_answers']['numRegs'] = str(num_regs)
    data['correct_answers']['regWidth'] = str(reg_width)
    data['correct_answers']['numWritePorts'] = str(num_write_ports)
    data['correct_answers']['numReadPorts'] = str(num_read_ports)
