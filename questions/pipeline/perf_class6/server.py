import random
'''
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
'''


def generate(data):
	inc_forward = True
	if inc_forward == True:
		data['params']['forwarding'] = 'has forwarding'
	else:
		data['params']['forwarding'] = 'does not have forwarding'
	data['params']['num_stages'] = 5

	num_cycles = 15

	num_insts = 6
	### BRANCH NOT TAKEN
	problem0 = []
	problem0.append('lw  $t4, 0($t2)')
	problem0.append('beq $t4, $s1, else')
	problem0.append('add $t2, $t2, 4')
	problem0.append('add $v0, $s1, 0')
	problem0.append('j   end_if')
	problem0.append('add $t0, $t0, -1')

	data['params']['problem0'] = problem0

	solution0 = [
	['f','d','e','m','w','','','','','','','','','',''],
	['','f','d','d','e','m','w','','','','','','','',''],
	['','','f','f','d','e','m','w','','','','','','',''],
	['','','','','f','d','e','m','w','','','','','',''],
	['','','','','','f','d','e','m','w','','','','',''],
	['','','','','','','','f','d','e','m','w','','','']
	]
	for k in range(1, len(problem0)):
		for i in range(num_cycles):
			data['correct_answers'][f'ans{k}{i}0'] = solution0[k][i]

	build_table(data, problem0, num_insts, num_cycles)

	num_insts = 5
	### BRANCH TAKEN
	problem1 = []
	problem1.append('lw  $t4, 0($t2)')
	problem1.append('beq $t4, $s1, else')
	problem1.append('add $t2, $t2, 8')
	problem1.append('sw  $t4, 0($t2)')
	problem1.append('add $t0, $t0, -1')

	data['params']['problem1'] = problem1

	solution1 = [
	['f','d','e','m','w','','','','','','','','','',''],
	['','f','d','d','e','m','w','','','','','','','',''],
	['','','','','','f','d','e','m','w','','','','',''],
	['','','','','','','f','d','e','m','w','','','',''],
	['','','','','','','','f','d','e','m','w','','','']
	]
	for k in range(1, len(problem1)):
		for i in range(num_cycles):
			data['correct_answers'][f'ans{k}{i}1'] = solution1[k][i]

	build_table1(data, problem1, num_insts, num_cycles)

	data['correct_answers']['avg_cycles'] = 12
	return data

		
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
			question_tablerows += f'<td><pl-string-embed answers-name="ans{row}{col}0" size="15" weight="1"></td>'
			print_stage = data['correct_answers'][f'ans{row}{col}0']
		question_tablerows += '</tr>'

	#print(question_tablerows)
	data['params']['questions_tablerows'] = question_tablerows

def build_table1(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32
	data['params']['inst_width1'] = str(INST_WIDTH) + 'px'
	data['params']['stage_width1'] = str(STAGE_WIDTH*num_cycles) + 'px'

	# create instruction table
	instructions_table = []
	instructions_table = (f'<tr><th style="width:{INST_WIDTH}px;">Instructions</th></tr>')
	question_tablerows = [] # Requires <pl-string-input> element
	for row in range(num_insts):
		instructions_table += f'<tr><th><code>{problem[row]}</code></th>'
	data['params']['instructions_table1'] = instructions_table

    # create stage table
	start = '<tr>'
	labels = "".join([f'<th>{label}</th>' for label in range(1,num_cycles+1)])
	end = '</tr>'
	first = f'<td style="width:{STAGE_WIDTH}px;">f</td><td style="width:{STAGE_WIDTH}px;">d</td><td style="width:{STAGE_WIDTH}px;">e</td><td style="width:{STAGE_WIDTH}px;">m</td><td style="width:{STAGE_WIDTH}px;">w</td>'
	for col in range(5, num_cycles):
		first += f'<td style="width:{STAGE_WIDTH}px;"> </td>'
	first += '</tr>'

	data['params']['tablelabels1'] = start + labels + end + first


	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			question_tablerows += f'<td><pl-string-embed answers-name="ans{row}{col}1" size="15" weight="1"></td>'
			print_stage = data['correct_answers'][f'ans{row}{col}1']
		question_tablerows += '</tr>'

	#print(question_tablerows)
	data['params']['questions_tablerows1'] = question_tablerows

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
			print_stage = data['submitted_answers'][f'ans{row}{col}0']
			question_tablerows += f'<td>{print_stage}</td>'
		question_tablerows += '</tr>'

	data['feedback']['submitted_tablerows'] = question_tablerows

def submission_table1(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32
	data['params']['inst_width1'] = str(INST_WIDTH) + 'px'
	data['params']['stage_width1'] = str(STAGE_WIDTH*num_cycles) + 'px'

	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			print_stage = data['submitted_answers'][f'ans{row}{col}1']
			question_tablerows += f'<td>{print_stage}</td>'
		question_tablerows += '</tr>'

	data['feedback']['submitted_tablerows1'] = question_tablerows

def grade(data):
	cell_count = 0
	correct_count = 0
	first_flag0 = 0
	feedback_row0 = 0
	feedback_col0 = 0
	first_flag1 = 0
	feedback_row1 = 0
	feedback_col1 = 0
	problem0 = data['params']['problem0']
	problem1 = data['params']['problem1']
	for row in range(1,6):
		for col in range(12):
			submitted = data["submitted_answers"][f'ans{row}{col}0']
			submitted = submitted.replace(" ", "")
			submitted = submitted.lower()
			correct = data['correct_answers'][f'ans{row}{col}0']
			if correct != '' or submitted != '':
				cell_count += 1
				if correct == submitted:
					correct_count += 1
				elif first_flag0 == 0:
					first_flag0 = 1
					feedback_row0 = row
					feedback_col0 = col + 1
	for row in range(1,5):
		for col in range(12):
			submitted = data["submitted_answers"][f'ans{row}{col}1']
			submitted = submitted.replace(" ", "")
			submitted = submitted.lower()
			correct = data['correct_answers'][f'ans{row}{col}1']
			if correct != '' or submitted != '':
				cell_count += 1
				if correct == submitted:
					correct_count += 1
				elif first_flag1 == 0:
					first_flag1 = 1
					feedback_row1 = row
					feedback_col1 = col + 1

	avg_score = 0
	if data['correct_answers']['avg_cycles'] == data['submitted_answers']['avg_cycles']:
		avg_score = 1
	data['score'] = correct_count/cell_count * 0.75 + avg_score * 0.25

	if correct_count != cell_count and first_flag0 == 1:
		data['feedback']['first_error0'] = f'<b>You made your first error on the branch <b>not taken</b> code on instruction <code>{problem0[feedback_row0]}</code>, cycle {feedback_col0}</b>'
	if correct_count != cell_count and first_flag1 == 1:
		data['feedback']['first_error1'] = f'<b>You made your first error on the branch <b>taken</b> code on instruction <code>{problem1[feedback_row1]}</code>, cycle {feedback_col1}</b>'

	submission_table(data, data['params']['problem0'], 6, 15)
	submission_table1(data, data['params']['problem1'], 5, 15)
