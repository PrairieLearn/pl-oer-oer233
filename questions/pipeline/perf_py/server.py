import random

MIPS_INSTRUCTIONS = {
# Uncomment the instructions you want to allow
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

'slt': {'op': '000000', 'func': '101010', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
'slti': {'op': '001010', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},

# Shift operations
'sll': {'op': '000000', 'func': '000000', 'type': 'R', 'rt':True, 'rd':True, 'shamt':True},
'srl': {'op': '000000', 'func': '000000', 'type': 'R', 'rt':True, 'rd':True, 'shamt':True},

# Niche ALU operations
# 'addiu': {'op': '001001', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# 'addu': {'op': '000000', 'func': '100001', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},
# 'subu': {'op': '000000', 'func': '100011', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},

#'lui': {'op': '001111', 'type': 'I', 'rt':True, 'imm':True},

# Jump operations
'j': {'op': '000010', 'type': 'J', 'addr':True},
#'jr': {'op': '000000', 'func': '001000', 'type': 'R', 'rs':True},
'jal': {'op': '000011', 'type': 'J', 'addr':True},

# Branching operations
'beq': {'op': '000100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'bne': {'op': '000101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},

# Niche Branch operations
# 'sltiu': {'op': '001011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# 'sltu': {'op': '000000', 'func': '101011', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},

# Mem operations
'lbu': {'op': '100100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lb': {'op': '100000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lhu': {'op': '100101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lh': {'op': '100001', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'lw': {'op': '100011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},

'sb': {'op': '101000', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sh': {'op': '101001', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'sw': {'op': '101011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
}

ALU_INSTRUCTIONS = {'add', 'addi', 'and', 'andi', 'nor', 'or', 'ori', 'sub', 'xor', 'xori', 'addiu', 'addu', 'subu'}
SFT_INSTRUCTIONS = {'sll', 'srl'}
BR_INSTRUCTIONS = {'beq', 'bne'}
JUMP_INSTRUCTIONS = {'j', 'jr', 'jal'}

LOAD_INSTRUCTIONS = {'lbu', 'lb', 'lhu', 'lh', 'lw'}
STORE_INSTRUCTIONS = {'sb', 'sh', 'sw'}
SLT_INSTRUCTIONS = {'slt', 'slti', 'sltiu', 'sltu'}

MEM_INSTRUCTIONS = LOAD_INSTRUCTIONS.union(STORE_INSTRUCTIONS)
ALU_INSTRUCTIONS = ALU_INSTRUCTIONS.union(SLT_INSTRUCTIONS)

REG_MAP = {4:"a0", 5:"a1", 6:"a2", 7:"a3", 
			8:"t0", 9:"t1", 10:"t2", 11:"t3", 12:"t4", 13:"t5", 14:"t6", 15:"t7",
			16:"s0", 17:"s1", 18:"s2", 19:"s3", 20:"s4", 21:"s5", 22:"s6", 23:"s7",
			24:"t8", 25:"t9"}

NUM_INSTS = 5
NUM_CYCLES = 20

# formats given instruction to string. Construct problem dependencies.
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
			s += '$' + rt + ', ' + '$' + rs + ', ' + hex(random.randint(0, 65535))

	elif inst in BR_INSTRUCTIONS:
		s += '$' + rt + ', ' + '$' + rs + ', label' + str(random.randint(0, 10))

	elif inst in SFT_INSTRUCTIONS:
		s += '$' + rd + ', ' + '$' + rt + ', ' + hex(random.randint(0, 31)) 

	elif inst in MEM_INSTRUCTIONS:
		s += '$' + rt + ', ' + str(random.randint(0, 16) * 4) + '($' + rs + ')'

	elif inst in JUMP_INSTRUCTIONS:
		if inst_type == 'J':
			s += 'label' + str(random.randint(0, 10))
		elif inst_type == 'R':
			s += '$' + rs
	return s



def generate(data):

# ALL THE CHANGABLE FLAGS:
	# include dependencies and number of forced dependencies
	inc_dep = True
	num_of_deps = random.randint(1,3)

	# enable flushing
	inc_flush = True
	# include forwarding
	inc_forward = random.choice([True, False])
	if inc_forward == True:
		data['params']['forwarding'] = 'has forwarding'
	else:
		data['params']['forwarding'] = 'does not have forwarding'

	# include load/store operations
	inc_mem = True
	# include branches (to enable flushing, turn on inc_flush)
	inc_br = True
	# include jumps (to enable flushing, turn on inc_flush)
	inc_jump = True

	# number of instructions
	# P.S. should not be too big if we don't want dependencies
	# don't make it 0, it'll break
	num_insts = NUM_INSTS
	num_cycles = NUM_CYCLES


# GERNERATED FLAGS FOR SOLUTION
	# fisrt cycle won't have dependency
	assert(num_of_deps < num_insts)
	# forced dependencies boolean for each cycle
	dep_bools = [True] * num_of_deps + [False] * (num_insts - 1 - num_of_deps)
	# randomize forced dependency
	random.shuffle(dep_bools)
	# no dependency in first cycle
	dep_bools = [False] + dep_bools + [False]

	# flushing flags for each stage
	flush_flags = []
	# load instruction flags for forwarding for each cycle
	load_bools = []
	# store instruction flags for fowarding edge case
	store_bools = []
	# dependency set for unenabling dependency
	deps = set()

# PROBLEM
	problem = []
	# problem read/write dependencies
	problem_reads = []
	problem_writes = []

# GENERATING PROBLEM AND SET FLAGS
	while (len(problem) < num_insts):
		# randomly pick an instruction
		inst = random.choice(list(MIPS_INSTRUCTIONS.keys()))

		# if instruction clashes with flag settings, skip
		if (not inc_br and inst in BR_INSTRUCTIONS):
			continue
		if (not inc_mem and inst in MEM_INSTRUCTIONS):
			continue
		if (not inc_jump and inst in JUMP_INSTRUCTIONS):
			continue

		# Random registers and setting dependencies
		rs_num = random.randint(4, 25)
		rt_num = random.randint(4, 25)
		rd_num = random.randint(4, 25)

		inst_type = MIPS_INSTRUCTIONS[inst]['type']

		# Dependencies
		if not inc_dep:
			# Generate registers that is not used in previous instructions
			while rs_num in deps:
				rs_num = random.randint(4, 25)
			while rt_num in deps:
				rt_num = random.randint(4, 25)
			while rd_num in deps:
				rd_num = random.randint(4, 25)

		# previous instruction write register for forced dependencies
		prev_write_dep = None if len(problem_writes) == 0 else problem_writes[-1]

		# Creating dependencies
		if inst_type == 'R':				
			if inst in SFT_INSTRUCTIONS:
				# forced dependency
				if inc_dep and prev_write_dep is not None and dep_bools[len(problem)]:
					rt_num = prev_write_dep
				else:
					rt_num = rt_num

				flush_flags.append('')
				deps.update([rt_num, rd_num])
				problem_reads.append([rt_num])
				problem_writes.append(rd_num)
			elif inst in JUMP_INSTRUCTIONS:
				# forced dependency
				if inc_dep and prev_write_dep is not None and dep_bools[len(problem)]:
					rs_num = prev_write_dep
				else:
					rs_num = rs_num

				# jump flush flag
				flush_flags.append('jump')
				deps.update([rs_num])
				problem_reads.append([rs_num])
				problem_writes.append(None)
			else:
				# forced dependency
				if inc_dep and prev_write_dep is not None and dep_bools[len(problem)]:
					rt_num = prev_write_dep
				else:
					rt_num = rt_num

				flush_flags.append('')
				deps.update([rs_num, rt_num, rd_num])
				problem_reads.append([rs_num, rt_num])
				problem_writes.append(rd_num)

		elif inst_type == 'I':
			# forced dependency
			if inc_dep and prev_write_dep is not None and dep_bools[len(problem)]:
				rs_num = prev_write_dep
			else:
				rs_num = rs_num

			deps.update([rs_num, rt_num])
			if inst in BR_INSTRUCTIONS or inst in STORE_INSTRUCTIONS:

				if inst in BR_INSTRUCTIONS:
					# branch flush flag
					flush_flags.append('branch')
				else:
					flush_flags.append('')

				problem_reads.append([rs_num, rt_num])
				problem_writes.append(None)
			else:
				flush_flags.append('')
				problem_reads.append([rs_num])
				problem_writes.append(rt_num)
		else:
			# jump flush flag
			flush_flags.append('jump')
			problem_reads.append([])
			problem_writes.append(None)

		if inc_dep:
			# if next instruction is enforced dependency and this instructions have no writes
			# or this instuction have dependency on last instruction and this instruction have no reads
			# get another instruction
			if dep_bools[len(problem) + 1] and problem_writes[-1] is None or \
				dep_bools[len(problem)] and not problem_reads[-1]:

				flush_flags = flush_flags[:-1]
				problem_reads = problem_reads[:-1]
				problem_writes = problem_writes[:-1]

			else:
				# this instruction is good
				# if current instruction is load instruction
				load_bools.append(inst in LOAD_INSTRUCTIONS)
				store_bools.append(inst in STORE_INSTRUCTIONS)
				# add to problem
				problem.append(format(inst, rs_num, rt_num, rd_num))


	# Sample manual problem (overwrite randomization)
	# problem = ['add $t0, $s5, $t6', 'ori $t2, $t0, 0x9cbf', 'srl $t4, $t6, 0x17', 'addi $s1, $s3, 0x39ee', 'sub $t0, $t9, $t4']
	# problem_reads = [['s5', 't6'], ['t0'], ['t6'], ['s3'], ['t9', 't4']]
	# problem_writes = ['t0', 't2', 't4', 's1', 't0']
	# flush_flags = ['', '', '', '', '']
	# load_bools = [False, False, False, False, False]
	# store_bools = [False, False, False, False, False]

# GET RESULTS
	stages = ['f','d','e','m','w']
	data['params']['num_stages'] = len(stages)
	last_index = {'f':0,'d':1,'e':2,'m':3,'w':4}
	last2_index = {'f':0,'d':1,'e':2,'m':3,'w':4}
	solution = [stages]
	prev_write = problem_writes[0]
	for k in range(1, len(problem)):
		reads = problem_reads[k]
		# cycles before instruction starts
		ops = [''] * (last_index['f'] + 1)

		# for flushing
		if inc_flush:
			# if last instruction is a branch or jump
			if flush_flags[k - 1] == 'branch':
				ops += (last_index['m'] - len(ops))* ['']
			elif flush_flags[k - 1] == 'jump':
				ops += (last_index['e'] - len(ops))* ['']

		# for each stage
		for i, c in enumerate(stages):
			ops.append(c)

			if not inc_forward:
				# if no forwarding
				if prev_write in reads and c == 'd':
					# if there is dependency
					ops += (last_index['w'] - last_index['d'] - 1) * ['d']
				elif k >= 2 and problem_writes[k - 2] in reads and c == 'd':
					if len(ops) - 1 < last2_index['w']:
						# append only if current decode is before the last 2 instruction's writeback
						ops += (last2_index['w'] - last_index['d'] - 1) * ['d']
				elif i < len(stages) - 1:
					# if not the last stages (writeback)
					if inc_flush and flush_flags[k - 1] != '':
						# fetch is shifted due to flushing, do nothing
						pass
					else:
						# extend stages according to last instruction's stages
						ops += (last_index[stages[i + 1]] - last_index[stages[i]] - 1) * stages[i]
			else:
				# there is forwarding
				if load_bools[k - 1] == True and prev_write in reads and c == 'd':
					if store_bools[k] and prev_write != reads[0]:
						# edge case that does not need fowarding
						# Make sure the read regs are added in the order of rs, rt if you are manually overwriting the problem
						# example of edge case
						# lw $s3, 20($a0)
						# sw $s3, 4($s7) => rs=$s7, rt=$s3
						pass
					else:
						# if last instruction is load and there is dependency
						ops += (last_index['m'] - last_index['d'] - 1) * 'd'
				elif i < len(stages) - 1:
					# if not the last stages (writeback)
					if inc_flush and flush_flags[k - 1] != '':
						# fetch is shifted due to flushing, do nothing
						pass
					else:
						# extend stages according to last instruction's stages
						ops += (last_index[stages[i + 1]] - last_index[stages[i]] - 1) * stages[i]

			# record stage appearance 2 instructions ago
			last2_index[c] = last_index[c]
			# record stage appearance in this instruction
			last_index[c] = len(ops) - 1

		# Fill in rest of the columns
		for x in range(len(ops), num_cycles):
			ops.append('')

		# add to solution
		solution.append(ops)
		# update this writing register for next cycle
		prev_write = problem_writes[k]

	for k in range(1, len(problem)):
		for i in range(num_cycles):
			data['correct_answers'][f'ans{k}{i}'] = solution[k][i]

	data['params']['problem'] = problem

	build_table(data, problem, num_insts, num_cycles)
	'''
# PRINT PROBLEM/SOLUTION
	print("problem:")
	print(*problem, sep= '\n')
	print()
	print("solution: ")
	print(*solution, sep='\n')
	'''
		
def build_table(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32
	data['params']['inst_width'] = str(INST_WIDTH) + 'px'
	data['params']['stage_width'] = str(STAGE_WIDTH*num_cycles) + 'px'

	# create instruction table
	instructions_table = []
	instructions_table = (f'<tr><th style="width:{INST_WIDTH}px;">Instructions</th></tr>')
	question_tablerows = [] # Requires <pl-string-input> element
	for row in range(num_insts):
		instructions_table += f'<tr><th><code>{problem[row]}</code></th>'
	data['params']['instructions_table'] = instructions_table

	# create stage table
	start = '<tr>'
	labels = "".join([f'<th>{label}</th>' for label in range(1,num_cycles+1)])
	end = '</tr>'
	first = f'<td style="width:{STAGE_WIDTH}px;">f</td><td style="width:{STAGE_WIDTH}px;">d</td><td style="width:{STAGE_WIDTH}px;">e</td><td style="width:{STAGE_WIDTH}px;">m</td><td style="width:{STAGE_WIDTH}px;">w</td>'
	for col in range(5, num_cycles):
		first += f'<td style="width:{STAGE_WIDTH}px;"> </td>'
	first += '</tr>'

	data['params']['tablelabels'] = start + labels + end + first


	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			question_tablerows += f'<td><pl-string-embed answers-name="ans{row}{col}" size="15" weight="1"></td>'
			print_stage = data['correct_answers'][f'ans{row}{col}']
		question_tablerows += '</tr>'

	#print(question_tablerows)
	data['params']['questions_tablerows'] = question_tablerows

def submission_table(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32
	data['params']['inst_width'] = str(INST_WIDTH) + 'px'
	data['params']['stage_width'] = str(STAGE_WIDTH*num_cycles) + 'px'

	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			print_stage = data['submitted_answers'][f'ans{row}{col}']
			question_tablerows += f'<td>{print_stage}</td>'
		question_tablerows += '</tr>'

	data['feedback']['submitted_tablerows'] = question_tablerows

def grade(data):
	cell_count = 0
	correct_count = 0
	first_flag = 0
	feedback_row = 0
	feedback_col = 0
	problem = data['params']['problem']
	for row in range(1,NUM_INSTS):
		for col in range(NUM_CYCLES):
			submitted = data["submitted_answers"][f'ans{row}{col}']
			submitted = submitted.replace(" ", "")
			submitted = submitted.lower()
			correct = data['correct_answers'][f'ans{row}{col}']
			if correct != '' or submitted != '':
				cell_count += 1
				if correct == submitted:
					correct_count += 1
				elif first_flag == 0:
					first_flag = 1
					feedback_row = row
					feedback_col = col + 1

	data['score'] = correct_count/cell_count

	if correct_count != cell_count:
		data['feedback']['first_error'] = f'<b>Your made you first error on the instruction <code>{problem[feedback_row]}</code>, cycle {feedback_col}</b>'

	submission_table(data, data['params']['problem'], NUM_INSTS, NUM_CYCLES)
