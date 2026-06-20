import random
import string
import math

MIPS_INSTRUCTIONS = {
# Uncomment the instructions you want to allow
# Basic ALU operations
#'add': {'op': '000000', 'func': '100000', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'addi': {'op': '001000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'and': {'op': '000000', 'func': '100100', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'andi': {'op': '001100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'nor': {'op': '000000', 'func': '100111', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'or': {'op': '000000', 'func': '100101', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'ori': {'op': '001101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'sub': {'op': '000000', 'func': '100010', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'xor': {'op': '000000', 'func': '100110', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'xori': {'op': '001110', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# Shift operations
#'sll': {'op': '000000', 'func': '000000', 'type': 'R', 'rt':True, 'rd':True, 'shamt':True},
#'srl': {'op': '000000', 'func': '000010', 'type': 'R', 'rt':True, 'rd':True, 'shamt':True},
# Niche ALU operations
#'addiu': {'op': '001001', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'addu': {'op': '000000', 'func': '100001', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'subu': {'op': '000000', 'func': '100011', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
# Branches
'j': {'op': '000010', 'type': 'J', 'addr':True},
'jr': {'op': '000000', 'func': '001000', 'type': 'R', 'rs':True},
'beq': {'op': '000100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'bne': {'op': '000101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'jal': {'op': '000011', 'type': 'J', 'addr':True},
#'lui': {'op': '001111', 'type': 'I', 'rt':True, 'imm':True},
#'slt': {'op': '000000', 'func': '101010', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'slti': {'op': '001010', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# Niche Branch operations
#'sltiu': {'op': '001011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'sltu': {'op': '000000', 'func': '101011', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
# Mem operations
#'lbu': {'op': '100100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'lb': {'op': '100000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'lhu': {'op': '100101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'lh': {'op': '100001', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'lw': {'op': '100011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'sb': {'op': '101000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'sh': {'op': '101001', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'sw': {'op': '101011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
}

MEM_INSTRUCTIONS = ['lbu', 'lhu', 'lh', 'lb', 'll', 'lw', 'sb', 'sc', 'sh', 'sw']

def generate(data):

    mips_inst = randomInst()

    data['params']['mips_inst'] = dict2asm(mips_inst)

    data['correct_answers']['mips_machine'] = dict2machine(mips_inst)

    return data

def grade(data):

    temp_str = data['submitted_answers']['mips_machine']
    temp_str = "".join(temp_str.split())
    if len(temp_str) != 32:
        data['partial_scores']['mips_machine']['feedback'] = f'Your machine code has {len(temp_str)} bits, but needs 32'
    else:
        hd = hammingDistance(data['submitted_answers']['mips_machine'], data['correct_answers']['mips_machine'], 32)

        data['partial_scores']['mips_machine']['feedback'] = f'You got {32-hd} of 32 bits correct'

def dict2machine(mips_dict):
    '''
    Convert an asm dictionary to 32-bit machine code
    '''

    name = mips_dict['op']
    #del mips_dict['op']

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
        machine = mips_inst['op']
        if 'rs' in mips_inst:
            machine += "{0:05b}".format(mips_dict['rs'])
        else:
            machine += '00000'
        if 'rt' in mips_inst:
            machine += "{0:05b}".format(mips_dict['rt'])
        else:
            machine += '00000'
        if 'imm' in mips_inst:
            if mips_dict['imm'] >= 0:
                machine += "{0:016b}".format(mips_dict['imm'])
            else:
                neg_imm = -1 * mips_dict['imm']
                neg_imm = (~neg_imm + 1) & 0xffff
                machine += "{0:016b}".format(neg_imm)
        else:
            machine += '00000'
        return machine
    elif mips_inst['type'] == 'J':
        return mips_inst['op'] + "{0:026b}".format((mips_dict['addr'] >> 2) & 0x3ffffff)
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
            if name in MEM_INSTRUCTIONS or name == 'beq' or name == 'bne':
                temp_imm = random.randint(-2**4,2**4)
                if name == 'lw' or name == 'sw' or name == 'beq' or name =='bne':
                    mips_inst[key] = temp_imm * 4
                elif name == 'lh' or name == 'sh' or name == 'lhu':
                    mips_inst[key] = temp_imm * 2
                else:
                    mips_inst[key] = temp_imm
            else:
                mips_inst[key] = random.randint(0, 2**15 - 1)
        if key == 'addr':
            mips_inst[key] = random.randint(0, 2**29 - 1) * 4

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
            asm += ' $' + str(mips_inst['rt']) + ', ' + str(mips_inst['imm']) + '($' + str(mips_inst['rs']) + ')'
        elif mips_inst['op'] == 'beq' or mips_inst['op'] == 'bne':
            asm += '$' + str(mips_inst['rs']) + ', $' + str(mips_inst['rt']) + ', ' + str(mips_inst['imm'])
        elif mips_inst['op'] == 'lui':
            asm += '$' + str(mips_inst['rt']) + ', ' + "{0:#0{1}x}".format(mips_inst['imm'],6)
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

REG_NAMES = {
'$zero':0,
'$at':1,
'$v0':2, '$v1':3, 
'$a0':4, '$a1':5, '$a2':6, '$a3':7,
'$t0':8, '$t1':9, '$t2':10, '$t3':11, '$t4':12, '$t5':13, '$t6':14, '$t7':15,
'$s0':16, '$s1':17, '$s2':18, '$s3':19, 's4':20, 's5':21, 's6':22, '$s7':23, 
'$t8':24, '$t9':25,
'$k0':26, '$k1':27,
'$gp':28, '$sp':29, '$fp':30,
'$ra':31
}
