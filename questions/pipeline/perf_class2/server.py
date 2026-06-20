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

# Jump operations
'j': {'op': '000010', 'type': 'J', 'addr':True},
'jr': {'op': '000000', 'func': '001000', 'type': 'R', 'rs':True},
'jal': {'op': '000011', 'type': 'J', 'addr':True},

# Branching operations
'beq': {'op': '000100', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
'bne': {'op': '000101', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},

# Niche Branch operations
# 'sltiu': {'op': '001011', 'type': 'I', 'rs':True, 'rt':True, 'imm': True},
# 'sltu': {'op': '000000', 'func': '101011', 'type': 'R', 'rs':True, 'rt':True, 'rd':True},

# Mem operations
#'lui': {'op': '001111', 'type': 'I', 'rt':True, 'imm':True},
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

LOAD_INSTRUCTIONS = {'lui', 'lbu', 'lb', 'lhu', 'lh', 'lw'}
STORE_INSTRUCTIONS = {'sb', 'sh', 'sw'}
SLT_INSTRUCTIONS = {'slt', 'slti', 'sltiu', 'sltu'}

MEM_INSTRUCTIONS = LOAD_INSTRUCTIONS.union(STORE_INSTRUCTIONS)
ALU_INSTRUCTIONS = ALU_INSTRUCTIONS.union(SLT_INSTRUCTIONS)

REG_MAP = {4:"a0", 5:"a1", 6:"a2", 7:"a3", 
			8:"t0", 9:"t1", 10:"t2", 11:"t3", 12:"t4", 13:"t5", 14:"t6", 15:"t7",
			16:"s0", 17:"s1", 18:"s2", 19:"s3", 20:"s4", 21:"s5", 22:"s6", 23:"s7",
			24:"t8", 25:"t9"}

NUM_INSTS = 4
NUM_CYCLES = 15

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
	inc_forward = True
	if inc_forward == True:
		data['params']['forwarding'] = 'has forwarding'
	else:
		data['params']['forwarding'] = 'does not have forwarding'
	data['params']['num_stages'] = 5

	problem = []
	problem.append('lw  $9, 4($7)')
	problem.append('lw  $5, 8($9)')
	problem.append('and $2, $5, $8')
	problem.append('add $4, $9, $2')

	data['params']['problem'] = problem

	solution = [
	['f','d','e','m','w','','','','','','','','','',''],
	['','f','d','d','e','m','w','','','','','','','',''],
	['','','f','f','d','d','e','m','w','','','','','',''],
	['','','','','f','f','d','e','m','w','','','','','']
	]
	for k in range(1, len(problem)):
		for i in range(NUM_CYCLES):
			data['correct_answers'][f'ans1{k}{i}'] = solution[k][i]

	build_table(data, problem, NUM_INSTS, NUM_CYCLES)

	solution2 = [
	['f','d','e','m','w','','','','','','','','','',''],
	['','f','d','d','d','e','m','w','','','','','','',''],
	['','','f','f','f','d','d','d','e','m','w','','','',''],
	['','','','','','f','f','f','d','d','d','e','m','w','']
	]
	for k in range(1, len(problem)):
		for i in range(NUM_CYCLES):
			data['correct_answers'][f'ans2{k}{i}'] = solution2[k][i]


	build_table2(data, problem, NUM_INSTS, NUM_CYCLES)

		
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
			question_tablerows += f'<td><pl-string-embed answers-name="ans1{row}{col}" size="15" weight="1"></td>'
			print_stage = data['correct_answers'][f'ans1{row}{col}']
		question_tablerows += '</tr>'

	#print(question_tablerows)
	data['params']['questions_tablerows'] = question_tablerows

def submission_table(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32

	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			print_stage = data['submitted_answers'][f'ans1{row}{col}']
			question_tablerows += f'<td>{print_stage}</td>'
		question_tablerows += '</tr>'

	data['feedback']['submitted_tablerows'] = question_tablerows

def build_table2(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32
	data['params']['inst_width2'] = str(INST_WIDTH) + 'px'
	data['params']['stage_width2'] = str(STAGE_WIDTH*num_cycles) + 'px'

	# create instruction table
	instructions_table = []
	instructions_table = (f'<tr><th style="width:{INST_WIDTH}px;">Instructions</th></tr>')
	question_tablerows = [] # Requires <pl-string-input> element
	for row in range(num_insts):
		instructions_table += f'<tr><th><code>{problem[row]}</code></th>'
	data['params']['instructions_table2'] = instructions_table

    # create stage table
	start = '<tr>'
	labels = "".join([f'<th>{label}</th>' for label in range(1,num_cycles+1)])
	end = '</tr>'
	first = f'<td style="width:{STAGE_WIDTH}px;">f</td><td style="width:{STAGE_WIDTH}px;">d</td><td style="width:{STAGE_WIDTH}px;">e</td><td style="width:{STAGE_WIDTH}px;">m</td><td style="width:{STAGE_WIDTH}px;">w</td>'
	for col in range(5, num_cycles):
		first += f'<td style="width:{STAGE_WIDTH}px;"> </td>'
	first += '</tr>'

	data['params']['tablelabels2'] = start + labels + end + first


	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			question_tablerows += f'<td><pl-string-embed answers-name="ans2{row}{col}" size="15" weight="1"></td>'
			print_stage = data['correct_answers'][f'ans2{row}{col}']
		question_tablerows += '</tr>'

	#print(question_tablerows)
	data['params']['questions_tablerows2'] = question_tablerows

def submission_table2(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32

	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			print_stage = data['submitted_answers'][f'ans2{row}{col}']
			question_tablerows += f'<td>{print_stage}</td>'
		question_tablerows += '</tr>'

	data['feedback']['submitted_tablerows2'] = question_tablerows


def grade(data):
	cell_count = 0
	correct_count = 0
	first_flag = 0
	feedback_row = 0
	feedback_col = 0
	feedback_prob = 'first'
	problem = data['params']['problem']
	for row in range(1,NUM_INSTS):
		for col in range(NUM_CYCLES):
			submitted = data["submitted_answers"][f'ans1{row}{col}']
			submitted = submitted.replace(" ", "")
			submitted = submitted.lower()
			correct = data['correct_answers'][f'ans1{row}{col}']
			if correct != '' or submitted != '':
				cell_count += 1
				if correct == submitted:
					correct_count += 1
				elif first_flag == 0:
					first_flag = 1
					feedback_row = row
					feedback_col = col + 1

	for row in range(1,NUM_INSTS):
		for col in range(NUM_CYCLES):
			submitted = data["submitted_answers"][f'ans2{row}{col}']
			submitted = submitted.replace(" ", "")
			submitted = submitted.lower()
			correct = data['correct_answers'][f'ans2{row}{col}']
			if correct != '' or submitted != '':
				cell_count += 1
				if correct == submitted:
					correct_count += 1
				elif first_flag == 0:
					first_flag = 1
					feedback_prob = 'second'
					feedback_row = row
					feedback_col = col + 1

	data['score'] = correct_count/cell_count

	if (correct_count != cell_count):
		data['feedback']['first_error'] = f'<b>You made your first error on the instruction <code>{problem[feedback_row]}</code>, cycle {feedback_col} in the {feedback_prob} problem.</b>'

	submission_table(data, data['params']['problem'], NUM_INSTS, NUM_CYCLES)
	submission_table2(data, data['params']['problem'], NUM_INSTS, NUM_CYCLES)
