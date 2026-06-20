def generate(data):
	num_cycles = 15
	num_insts = 6

	### BRANCH TAKEN
	problem0 = []
	problem0.append('li $v0, 0')
	problem0.append('beq $a0, 0, pc_done')
	problem0.append('and $t0, $a0, 1')
	problem0.append('srl $a0, $a0, 1')
	problem0.append('beq $t0, 0, pc_loop')
	problem0.append('beq $a0, 0, pc_done')

	data['params']['problem0'] = problem0

	solution0 = [
	['f','d','e','m','w','','','','','','','','','',''],
	['','f','d','e','m','w','','','','','','','','',''],
	['','','f','d','e','m','w','','','','','','','',''],
	['','','','f','d','e','m','w','','','','','','',''],
	['','','','','f','d','e','m','w','','','','','',''],
	['','','','','','','','f','d','e','m','w','','','']
	]
	for k in range(1, len(problem0)):
		for i in range(num_cycles):
			data['correct_answers'][f'ans{k}{i}0'] = solution0[k][i]

	build_table(data, problem0, num_insts, num_cycles)

	num_insts = 8
	### BRANCH NOT TAKEN
	problem1 = []
	problem1.append('li $v0, 0')
	problem1.append('beq $a0, 0, pc_done')
	problem1.append('and $t0, $a0, 1')
	problem1.append('srl $a0, $a0, 1')
	problem1.append('beq $t0, 0, pc_loop')
	problem1.append('add $v0, $v0, 1')
	problem1.append('j pc_loop')
	problem1.append('beq $a0, 0, pc_done')

	data['params']['problem1'] = problem1

	solution1 = [
	['f','d','e','m','w','','','','','','','','','',''],
	['','f','d','e','m','w','','','','','','','','',''],
	['','','f','d','e','m','w','','','','','','','',''],
	['','','','f','d','e','m','w','','','','','','',''],
	['','','','','f','d','e','m','w','','','','','',''],
	['','','','','','f','d','e','m','w','','','','',''],
	['','','','','','','f','d','e','m','w','','','',''],
	['','','','','','','','','f','d','e','m','w','','']

	]
	for k in range(1, len(problem1)):
		for i in range(num_cycles):
			data['correct_answers'][f'ans{k}{i}1'] = solution1[k][i]

	build_table1(data, problem1, num_insts, num_cycles)

	data['correct_answers']['avg_cycles'] = 6.5

	num_insts = 7
	### BRANCH NOT TAKEN
	problem2 = []
	problem2.append('li $v0, 0')
	problem2.append('beq $a0, 0, pc_done')
	problem2.append('and $t0, $a0, 1')
	problem2.append('srl $a0, $a0, 1')
	problem2.append('add $v0, $t0, 1')
	problem2.append('j pc_loop')
	problem2.append('beq $a0, 0, pc_done')

	data['params']['problem2'] = problem2

	solution2 = [
	['f','d','e','m','w','','','','','','','','','',''],
	['','f','d','e','m','w','','','','','','','','',''],
	['','','f','d','e','m','w','','','','','','','',''],
	['','','','f','d','e','m','w','','','','','','',''],
	['','','','','f','d','e','m','w','','','','','',''],
	['','','','','','f','d','e','m','w','','','','',''],
	['','','','','','','','f','d','e','m','w','','','']
	]
	for k in range(1, len(problem2)):
		for i in range(num_cycles):
			data['correct_answers'][f'ans{k}{i}2'] = solution2[k][i]

	build_table2(data, problem2, num_insts, num_cycles)

	data['correct_answers']['avg_cycles_no_branch'] = 6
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
			question_tablerows += f'<td><pl-string-embed answers-name="ans{row}{col}2" size="15" weight="1"></td>'
			print_stage = data['correct_answers'][f'ans{row}{col}2']
		question_tablerows += '</tr>'

	#print(question_tablerows)
	data['params']['questions_tablerows2'] = question_tablerows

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

def submission_table2(data, problem, num_insts, num_cycles):
	# Build the first row of the table
	# which is a row of labels
	# format width of tables
	INST_WIDTH = 200
	STAGE_WIDTH = 32
	data['params']['inst_width2'] = str(INST_WIDTH) + 'px'
	data['params']['stage_width2'] = str(STAGE_WIDTH*num_cycles) + 'px'

	question_tablerows = '' # Requires <pl-string-input> element
	for row in range(1,num_insts):
		question_tablerows += '<tr>' # Requires <pl-string-input> element

		for col in range(num_cycles):
			print_stage = data['submitted_answers'][f'ans{row}{col}2']
			question_tablerows += f'<td>{print_stage}</td>'
		question_tablerows += '</tr>'

	data['feedback']['submitted_tablerows2'] = question_tablerows

def grade(data):
	cell_count = 0
	correct_count = 0
	first_flag0 = 0
	feedback_row0 = 0
	feedback_col0 = 0
	first_flag1 = 0
	feedback_row1 = 0
	feedback_col1 = 0
	first_flag2 = 0
	feedback_row2 = 0
	feedback_col2 = 0
	problem0 = data['params']['problem0']
	problem1 = data['params']['problem1']
	problem2 = data['params']['problem2']
	for row in range(1,6):
		for col in range(15):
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
	for row in range(1,8):
		for col in range(15):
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
	for row in range(1,7):
		for col in range(15):
			submitted = data["submitted_answers"][f'ans{row}{col}2']
			submitted = submitted.replace(" ", "")
			submitted = submitted.lower()
			correct = data['correct_answers'][f'ans{row}{col}2']
			if correct != '' or submitted != '':
				cell_count += 1
				if correct == submitted:
					correct_count += 1
				elif first_flag2 == 0:
					first_flag2 = 1
					feedback_row2 = row
					feedback_col2 = col + 1

	score = correct_count/cell_count * .5
	if data['submitted_answers']['avg_cycles'] == data['correct_answers']['avg_cycles']:
		score += .25
	if data['submitted_answers']['avg_cycles_no_branch'] == data['correct_answers']['avg_cycles_no_branch']:
		score += .25


	data['score'] = score

	if correct_count != cell_count and first_flag0 == 1:
		data['feedback']['first_error0'] = f'<b>Your made you first error on the branch <b>taken</b> code on instruction <code>{problem0[feedback_row0]}</code>, cycle {feedback_col0}</b>'
	if correct_count != cell_count and first_flag1 == 1:
		data['feedback']['first_error1'] = f'<b>Your made you first error on the branch <b>not taken</b> code on instruction <code>{problem1[feedback_row1]}</code>, cycle {feedback_col1}</b>'
	if correct_count != cell_count and first_flag2 == 1:
		data['feedback']['first_error2'] = f'<b>Your made you first error on the branchless code on instruction <code>{problem2[feedback_row2]}</code>, cycle {feedback_col2}</b>'

	submission_table(data, data['params']['problem0'], 6, 15)
	submission_table1(data, data['params']['problem1'], 8, 15)
	submission_table2(data, data['params']['problem2'], 7, 15)