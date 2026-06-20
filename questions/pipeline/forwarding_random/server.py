import random
import string
import math
import numpy as np

MIPS_INSTRUCTIONS = {
# Uncomment the instructions you want to allow
# Basic ALU operations
'add': {'op': '000000', 'func': '100000', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'addi': {'op': '001000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'and': {'op': '000000', 'func': '100100', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'andi': {'op': '001100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'or': {'op': '000000', 'func': '100101', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'ori': {'op': '001101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},

# Mem operations
'lb': {'op': '100000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lbu': {'op': '100000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lw': {'op': '100011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},

'sb': {'op': '101000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sw': {'op': '101011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
}

ALU_INSTRUCTIONS = {'add', 'addi', 'and', 'andi', 'or', 'ori'}

LOAD_INSTRUCTIONS = {'lb', 'lw', 'lbu'}
STORE_INSTRUCTIONS = {'sb', 'sw'}

MEM_INSTRUCTIONS = LOAD_INSTRUCTIONS.union(STORE_INSTRUCTIONS)
#ALU_INSTRUCTIONS = ALU_INSTRUCTIONS.union(SLT_INSTRUCTIONS)

REG_MAP = {4:"a0", 5:"a1", 6:"a2", 7:"a3", 
			8:"t0", 9:"t1", 10:"t2", 11:"t3", 12:"t4", 13:"t5", 14:"t6", 15:"t7",
			16:"s0", 17:"s1", 18:"s2", 19:"s3", 20:"s4", 21:"s5", 22:"s6", 23:"s7",
			24:"t8", 25:"t9"}

def format(inst, rs_num, rt_num, rd_num):
	# generate random values for regs and immediates
	s = inst + ' '
	inst_type = MIPS_INSTRUCTIONS[inst]['type']

	rs = REG_MAP[rs_num]
	rt = REG_MAP[rt_num]
	rd = REG_MAP[rd_num]

	# Formatting
	if inst in ALU_INSTRUCTIONS:
		if inst_type == 'R':
			s += '$' + rd + ', ' + '$' + rs + ', $' + rt
		elif inst_type == 'I':
			s += '$' + rt + ', ' + '$' + rs + ', ' + str(random.randint(0, 9))
	elif inst in MEM_INSTRUCTIONS:
		s += '$' + rt + ', ' + str(random.randint(0, 16) * 4) + '($' + rs + ')'

	return s

def generate(data):

	problem = []
	inst = ['','','']

	# problem read/write dependencies
	problem_Areads = [0,0,0]
	problem_Breads = [0,0,0]
	problem_writes = [0,0,0]
	problem_loads = [0,0,0]
	problem_stores = [0,0,0]

# GENERATE PROBLEM AND TRACK DEPENDENCIES
	for ii in range(3):
		# randomly pick an instruction
		inst[ii] = random.choice(list(MIPS_INSTRUCTIONS.keys()))

		# Random registers and setting dependencies
		if problem_loads[0] == 1 and ii == 1:  # if wb stage is a load, force no dependency in mem stage
			rs_num = random.randint(12,14)
		elif problem_loads[1] == 1 and ii == 2: # if mem stage is a load, force no dependency in exe stage
			rs_num = random.randint(12,14)
		else:
			rs_num = random.randint(8, 9) # allow any other dependency

		if problem_loads[0] == 1 and ii == 1 and MIPS_INSTRUCTIONS[inst[1]]['type'] == 'R': # if wb stage is a load and mem stage is R-type, force no dependency in mem stage
			rt_num = random.randint(12,14)
		elif problem_loads[1] == 1 and ii == 2 and MIPS_INSTRUCTIONS[inst[2]]['type'] == 'R': # if mem stage is a load and exe stage is R-type, force no dependency in exe stage
			rt_num = random.randint(12,14)
		elif problem_loads[1] == 1 and ii == 2 and inst[2] in STORE_INSTRUCTIONS: # if mem stage is a load and exe stage is a store, force no dependency
			rt_num = random.randint(12,14)
		elif problem_loads[0] == 1 and ii == 1 and inst[1] in STORE_INSTRUCTIONS: # if wb stage is a load and mem stage is a store, force a dependency
			rt_num = problem_writes[0]
		else:
			rt_num = random.randint(8, 9) # allow any other dependency
		rd_num = random.randint(8, 9)

		inst_type = MIPS_INSTRUCTIONS[inst[ii]]['type']

		# Creating dependencies
		if inst_type == 'R':				
			problem_Areads[ii] = rs_num
			problem_Breads[ii] = rt_num
			problem_writes[ii] = rd_num

		else:
			if inst[ii] in STORE_INSTRUCTIONS:
				problem_Areads[ii] = rs_num
				problem_Breads[ii] = rt_num
				problem_stores[ii] = 1
			elif inst[ii] in LOAD_INSTRUCTIONS:
				problem_Areads[ii] = rs_num
				problem_writes[ii] = rt_num
				problem_loads[ii] = 1
			else:
				problem_Areads[ii] = rs_num
				problem_writes[ii] = rt_num

		data['params'][f'inst{ii}'] = format(inst[ii], rs_num, rt_num, rd_num)

	if problem_writes[1] != 0 and problem_writes[1] == problem_Areads[2]:
		data['correct_answers']['forwardA'] = '10'
	elif problem_writes[0] != 0 and problem_writes[0] == problem_Areads[2]:
		data['correct_answers']['forwardA'] = '01'
	else:
		data['correct_answers']['forwardA'] = '00'

	if problem_writes[1] != 0 and problem_writes[1] == problem_Breads[2]:
		data['correct_answers']['forwardB'] = '10'
	elif problem_writes[0] != 0 and problem_writes[0] == problem_Breads[2]:
		data['correct_answers']['forwardB'] = '01'
	else:
		data['correct_answers']['forwardB'] = '00'

	if problem_loads[0] == 1 and problem_Breads[1] == problem_writes[0]:
		data['correct_answers']['forwardC'] = '1'
	else:
		data['correct_answers']['forwardC'] = '0'


	return data