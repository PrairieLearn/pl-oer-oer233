import random
import string

MEM_INSTRUCTIONS = ['lbu', 'lhu', 'll', 'lw', 'sb', 'sc', 'sh', 'sw']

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

def randomInst():
    '''
    Generates a random asm dictionary
    '''
    name = random.choice(list(MIPS_INSTRUCTIONS.keys()))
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
            asm += ' $' + str(mips_inst['rt']) + ', ' + str(mips_inst['imm']) + '(' + str(mips_inst['rs']) + ')'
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

def hammingDistance(m, n, len):
    m = m.strip(' ')
    m = m.replace(' ', '')
    hd = 0
    for ii in range(len):
        if n[ii] != m[ii]:
            hd += 1

    return hd