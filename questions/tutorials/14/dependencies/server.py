import random
import string
import math
import numpy as np

MIPS_INSTRUCTIONS = {
# Uncomment the instructions you want to allow
# Basic ALU operations
'add': {'op': '000000', 'func': '100000', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'addi': {'op': '001000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'and': {'op': '000000', 'func': '100100', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
#'andi': {'op': '001100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
#'or': {'op': '000000', 'func': '100101', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'ori': {'op': '001101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sub': {'op': '000000', 'func': '100010', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},

# Mem operations
'lb': {'op': '100000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# 'lbu': {'op': '100000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lw': {'op': '100011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},

'sb': {'op': '101000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sw': {'op': '101011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
}

ALU_INSTRUCTIONS = {'add', 'addi', 'and', 'andi', 'or', 'ori', 'sub'}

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
	s = ' '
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
		s += '$' + rt + ', ' + str(random.randint(0, 2) * 4) + '($' + rs + ')'

	return s

def generate(data):

	# generate instructions and loop until at least one dependency exists in the variant
	while True:

		#problem = []
		inst = ['','','','']

		# problem read/write dependencies
		problem_Areads = [0,0,0,0]	# rs_num
		problem_Breads = [0,0,0,0]	# rt_num
		problem_writes = [0,0,0,0]	# rd_num (only for R inst)
		problem_loads = [0,0,0,0]	# 1 if a load inst
		problem_stores = [0,0,0,0]	# 1 if a store inst


		# GENERATE PROBLEM AND TRACK DEPENDENCIES
		for ii in range(4):
			# randomly pick an instruction
			inst[ii] = random.choice(list(MIPS_INSTRUCTIONS.keys()))

			rs_num = random.randint(8,11)
			rt_num = random.randint(8,11)
			rd_num = random.randint(8,11)

			inst_type = MIPS_INSTRUCTIONS[inst[ii]]['type']

			# record info about the inst (reg nums, whether load or store inst) 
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

			data['params'][f'inst{ii}'] = inst[ii]
			data['params'][f'reg{ii}'] = format(inst[ii], rs_num, rt_num, rd_num)


		# check first three instructions for any dependency producers
		final_html = ""
		exists_dependencies = False

		for inst in range(3):
			dependency_html_template = "<pl-graph-line origin='{\"x\": 40, \"y\": 40}' offset-tol-x=\"15\" offset-tol-y=\"12\" end-points='[{\"x\": 90, \"y\": "
			dependency_html_template += str(-20 - (inst * 60))
			dependency_html_template += "}, {\"x\": "

			range_start = inst + 1
			write_reg = problem_writes[inst]

			if write_reg != 0:
				# check if current write reg is a producer for any subsequent consumers (not applicable for store inst)
				for i in range(range_start, 4):
					if problem_Areads[i] == write_reg:
						current_dependency_html = dependency_html_template

						# discovered dependency with rs
						if problem_loads[i] == 1 or problem_stores[i] == 1:
							# format for store/load inst
							current_dependency_html += "165, \"y\": "
							current_dependency_html += str(-20 - (i * 60))
							current_dependency_html += "}]'> </pl-graph-line>\n"
							exists_dependencies = True
						else:
							# format for R type inst
							current_dependency_html += "140, \"y\": "
							current_dependency_html += str(-20 - (i * 60))
							current_dependency_html += "}]'> </pl-graph-line>\n"
							exists_dependencies = True

						final_html += current_dependency_html
					
					if problem_Breads[i] == write_reg:
						current_dependency_html = dependency_html_template

						# discovered dependency with rt 
						if problem_stores[i] == 1:
							# format for store inst
							current_dependency_html += "90, \"y\": "
							current_dependency_html += str(-20 - (i * 60))
							current_dependency_html += "}]'> </pl-graph-line>\n"
							exists_dependencies = True
						else:	
							# format for R type inst
							current_dependency_html += "200, \"y\": "
							current_dependency_html += str(-20 - (i * 60))
							current_dependency_html += "}]'> </pl-graph-line>\n"
							exists_dependencies = True

						final_html += current_dependency_html
					if problem_writes[i] == write_reg:
						break


		data['params'][f'dependency_lines_html'] = final_html

		if exists_dependencies:
			return data
