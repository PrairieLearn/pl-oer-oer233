import random
import string
import math

MIPS_ALU_INSTRUCTIONS = {
# Basic ALU operations
'add': {'op': '000000', 'func': '100000', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'addi': {'op': '001000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'and': {'op': '000000', 'func': '100100', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'andi': {'op': '001100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'nor': {'op': '000000', 'func': '100111', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'or': {'op': '000000', 'func': '100101', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'ori': {'op': '001101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sub': {'op': '000000', 'func': '100010', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'xor': {'op': '000000', 'func': '100110', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'xori': {'op': '001110', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# Niche ALU operations
#'addiu': {'op': '001001', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'addu': {'op': '000000', 'func': '100001', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'subu': {'op': '000000', 'func': '100011', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
}
MIPS_CTRL_DATA_INSTRUCTIONS = {
# Branches
#'j': {'op': '000010', 'type': 'J', 'addr':True},
'jr': {'op': '000000', 'func': '001000', 'type': 'R', 'rs':True},
'beq': {'op': '000100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'bne': {'op': '000101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'jal': {'op': '000011', 'type': 'J', 'addr':True},
'slt': {'op': '000000', 'func': '101010', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'slti': {'op': '001010', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# Mem operations
'lbu': {'op': '100100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lb': {'op': '100000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lw': {'op': '100011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sb': {'op': '101000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sw': {'op': '101011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
}

MIPS_INSTRUCTIONS = MIPS_ALU_INSTRUCTIONS.copy()
MIPS_INSTRUCTIONS.update(MIPS_CTRL_DATA_INSTRUCTIONS)

MEM_INSTRUCTIONS = ['lbu', 'lb', 'lhu', 'll', 'lw', 'sb', 'sc', 'sh', 'sw']

def generate(data):

    order = random.randint(0,1)
    if order == 0:
        mips_inst0 = randomALUInst()
        mips_inst1 = randomCDInst()
    else:
        mips_inst1 = randomALUInst()
        mips_inst0 = randomCDInst()

    data['params']['mips_inst0'] = dict2asm(mips_inst0)
    data['params']['mips_inst1'] = dict2asm(mips_inst1)

    mc0 = asm2machine(mips_inst0)
    mc1 = asm2machine(mips_inst1)

    machine_code = mc0 + mc1
    start_address = random.randint(0,2**31)
    data['params']['addr'] = "{0:#0{1}x}".format(start_address, 10)
    
    flag = 0
    word = 0
    byte = 3
    final_data = []
    for ii in range(12):
        if flag == 0:
            if start_address & 3 == 0:
                flag = 1
                final_data.append("{0:#0{1}x}".format(int(machine_code[word*32+byte*8:word*32+byte*8+8], 2), 4))
                byte -= 1
            else:
                final_data.append('NA')
        else:
            if word == 2:
                final_data.append('NA')
            elif byte == 0:
                final_data.append("{0:#0{1}x}".format(int(machine_code[word*32+byte*8:word*32+byte*8+8], 2), 4))
                word += 1
                byte = 3
            else:
                final_data.append("{0:#0{1}x}".format(int(machine_code[word*32+byte*8:word*32+byte*8+8], 2), 4))
                byte -= 1

        start_address += 1

    data["correct_answers"]["inst_mem"] = final_data


    return data

def asm2machine(mips_dict):
    '''
    Convert an asm dictionary to 32-bit machine code
    '''

    # get and remove instruction mnemonic
    if isinstance(mips_dict, str):
        print('STILL NEED TO WRITE STRING PARSER')
        return ''

    name = mips_dict['op']
    del mips_dict['op']

    # check if instruction is valid
    if isValidInst(mips_dict, name) == '':
        return ''

    mips_inst = MIPS_INSTRUCTIONS[name]
    if mips_inst['type'] == 'R':
        machine = mips_inst['op']
        if 'rs' in mips_inst:
            machine += "{0:05b}".format(mips_dict['rs'])
        else:
            machine += '00000'
        if 'rt' in mips_inst:
            machine += "{0:05b}".format(mips_dict['rt'])
        else:
            machine += '00000'
        if 'rd' in mips_inst:
            machine += "{0:05b}".format(mips_dict['rd'])
        else:
            machine += '00000'
        if 'shamt' in mips_inst:
            machine += "{0:05b}".format(mips_dict['shamt'])
        else:
            machine += '00000'
        machine += mips_inst['func']
        return machine
    elif mips_inst['type'] == 'I':
        return mips_inst['op'] + "{0:05b}".format(mips_dict['rs']) + "{0:05b}".format(mips_dict['rt']) + "{0:016b}".format(mips_dict['imm'])
    elif mips_inst['type'] == 'J':
        return mips_inst['op'] + "{0:026b}".format(mips_dict['addr'])
    else:
        print("Error in MIPS Instruction look-up table")
        return ''

def isValidInst(mips_dict, name):
    '''
    Checks if asm dictionary is a valid instruction and that all fields are included and formatted correctly
    '''
    if not name in MIPS_INSTRUCTIONS:
        print("Invalid instruction")
        return ''

    mips_inst = MIPS_INSTRUCTIONS[name]

    for key in mips_dict:
        if not key in mips_inst:
            print("Invalid field for instruction")
            return ''

    for key in mips_inst:
        if not key in mips_dict and key != 'op' and key != 'func' and key != 'type':
            print("Missing a field for instruction")
            return ''

def randomALUInst():
    '''
    Generates a random asm dictionary
    '''
    name = random.choice(list(MIPS_ALU_INSTRUCTIONS.keys()))
    mips_inst = {'op':name}

    for key in MIPS_INSTRUCTIONS[name]:
        if key == 'rs' or key == 'rt' or key == 'rd' or key == 'shamt':
            mips_inst[key] = random.randint(0, 31)
        if key == 'imm':
            mips_inst[key] = random.randint(0, 2**16 - 1)
        if key == 'addr':
            mips_inst[key] = random.randint(0, 2**26 - 1)

    return mips_inst

def randomCDInst():
    '''
    Generates a random asm dictionary
    '''
    name = random.choice(list(MIPS_CTRL_DATA_INSTRUCTIONS.keys()))
    mips_inst = {'op':name}

    for key in MIPS_INSTRUCTIONS[name]:
        if key == 'rs' or key == 'rt' or key == 'rd' or key == 'shamt':
            mips_inst[key] = random.randint(0, 31)
        if key == 'imm':
            mips_inst[key] = random.randint(0, 2**16 - 1)
        if key == 'addr':
            mips_inst[key] = random.randint(0, 2**26 - 1)

    return mips_inst

def dict2asm(mips_inst):
    '''
    Converts asm dictionary to a properly formatted assembly instruction
    No support for labels yet.
    '''

    #get instruction type
    instType = MIPS_INSTRUCTIONS[mips_inst['op']]['type']

    #get and format instruction name to be 7 characters wide
    asm = "{:<7}".format(mips_inst['op'])

    if instType == 'J':
        asm += hex(mips_inst['addr'])
    if instType == 'I':
        if mips_inst['op'] in MEM_INSTRUCTIONS:
            asm += '$' + str(mips_inst['rt']) + ', ' + hex(mips_inst['imm']) + '($' + str(mips_inst['rs']) + ')'
        elif mips_inst['op'] == 'beq' or mips_inst['op'] == 'bne':
            asm += '$' + str(mips_inst['rs']) + ', $' + str(mips_inst['rt']) + ', ' + "{0:#0{1}x}".format(mips_inst['imm'],6)
        else:
            asm += '$' + str(mips_inst['rt']) + ', $' + str(mips_inst['rs']) + ', ' + "{0:#0{1}x}".format(mips_inst['imm'],6)
    if instType == "R":
        if 'rd' in mips_inst and 'rt' in mips_inst and 'rs' in mips_inst:
            asm += '$' + str(mips_inst['rd']) + ', $' + str(mips_inst['rs']) + ', $' + str(mips_inst['rt'])
        if 'rd' in mips_inst and 'rt' in mips_inst and 'shamt' in mips_inst:
            asm += '$' + str(mips_inst['rd']) + ', $' + str(mips_inst['rt']) + ', ' + str(mips_inst['shamt'])
        if not 'rd' in mips_inst and not 'rt' in mips_inst and 'rs' in mips_inst:
            asm += '$' + str(mips_inst['rs'])


    return asm