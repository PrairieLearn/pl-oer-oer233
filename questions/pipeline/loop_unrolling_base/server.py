NUM_INSTS = 9
NUM_CYCLES = 17

def generate(data):

	with open(f'feedback.txt', 'r', encoding='utf-8') as file:
	    data["params"]["feedback"] = file.read()

	with open(f'naive.txt', 'r', encoding='utf-8') as file:
	    data["params"]["naive"] = file.read()

	with open(f'smart.txt', 'r', encoding='utf-8') as file:
	    data["params"]["smart"] = file.read()

	data["correct_answers"]["cycles"] = 55

	data['params']['num_stages'] = 5

	problem = []
	problem.append('li $t0, 0')
	problem.append('li $t1, 1')
	problem.append('bge $t0, $a1, loop_done')
	problem.append('mul $t1, $t1, $a0')
	problem.append('add $t0, $t0, 1')
	problem.append('blt $t0, $a1, loop')
	problem.append('mul $t1, $t1, $a0')
	problem.append('add $t0, $t0, 1')
	problem.append('blt $t0, $a1, loop')

	data['params']['problem'] = problem

	solution = [
	['f','d','e','m','w','','','','','','','','','','','',''],
	['','f','d','e','m','w','','','','','','','','','','',''],
	['','','f','d','e','m','w','','','','','','','','','',''],
	['','','','f','d','e','m','w','','','','','','','','',''],
	['','','','','f','d','e','m','w','','','','','','','',''],
	['','','','','','f','d','e','m','w','','','','','','',''],
	['','','','','','','','','f','d','e','m','w','','','',''],
	['','','','','','','','','','f','d','e','m','w','','',''],
	['','','','','','','','','','','f','d','e','m','w','',''],
	]
	for k in range(1, len(problem)):
		for i in range(NUM_CYCLES):
			data['correct_answers'][f'ans{k}{i}'] = solution[k][i]

	build_table(data, problem, NUM_INSTS, NUM_CYCLES)

		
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

	score = 0
	score += correct_count/cell_count*.5 
	if data['submitted_answers']['cycles'] == data['correct_answers']['cycles']:
		score += .5

	data['score'] = score

	if correct_count != cell_count:
		data['feedback']['first_error'] = f'<b>Your made you first error on the instruction <code>{problem[feedback_row]}</code>, cycle {feedback_col}</b>'

	submission_table(data, data['params']['problem'], NUM_INSTS, NUM_CYCLES)