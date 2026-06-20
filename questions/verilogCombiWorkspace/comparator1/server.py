import random

def generate(data):

	preamble = '''module comparator1(pout, qout, a, b, pin, qin);
  output pout, qout;
  input  a, b, pin, qin;

'''
	wires = '''\n  // wire declarations
  wire   not_p, not_q, not_a, not_b;
'''

	# Product terms needed for comparator circuit
	p_products = [2, 8, 9, 10, 11, 12, 13, 14, 15]
	q_products = [1, 4, 5, 6, 7, 12, 13, 14, 15]

	# add a bug for which p product terms to include
	bug = random.choice([0, 1, 3, 4, 5, 6, 7])
	to_replace = random.randint(0,len(p_products)-1)
	p_products[to_replace] = bug
	p_products.sort()

	p_wires = f'  wire   '
	for x in range(len(p_products)):
		if x < len(p_products) - 1:
			p_wires += f'po{p_products[x]}, '
		else:
			p_wires += f'po{p_products[x]};\n'

	# remove one product term from q
	bug = random.choice(q_products)
	q_products.remove(bug)

	q_wires = f'  wire   '
	for x in range(len(q_products)):
		if x < len(q_products) - 1:
			q_wires += f'po{q_products[x]}, '
		else:
			q_wires += f'po{q_products[x]};\n'


	wires += p_wires + q_wires

	###########################################
	### GENERATE ALL POSSIBLE PRODUCT TERMS ###
	###########################################
	# Adds syntax bugs to random product terms
	
	bools = ['pin', 'qin', 'a', 'b']
	not_bools = ['not_p', 'not_q', 'not_a', 'not_b']

	gate_bugs = ['add', 'ans', 'andd', 'snd']

	not_gates = '  // input complements\n'
	bug = random.randint(0, 3) # pick one set of bugs
	if bug == 0:
		not_gates += '''  not  np(not_p, p);
  not  nq(not_q, q);
  not  na(not_a, a);
  not  nb(not_b, b);
'''
	elif bug == 1:
		not_gates += '''  not  np(not_pin, pin);
  not  nq(not_qin, qin);
  not  na(not_a, a);
  not  nb(not_b, b);
'''
	elif bug == 2:
		not_gates += '''  not  np(not_p, pin);
  not  nq(not_q, qin);
  not  na(not_a, ain);
  not  nb(not_b, bin);
'''
	elif bug == 3:
		not_gates += '''  not  np(not_p, pin)
  not  nq(not_q, qin)
  not  na(not_a, a)
  not  nb(not_b, b)
'''

	p_gates = '\n  // po\n'
	q_gates = '\n  // qo\n'
	for x in range(16):
		gate_typo = random.randint(0,10)
		p_gate = f'  and  p{x}(po{x}' 	# initialize Verilog gate

		if gate_typo == 0:
			p_gate.replace('and', random.choice(gate_bugs))

		gate_typo = random.randint(0,2)
		if x < 10 and gate_typo == 0:
			q_gate = f'  and  q{x}(qo{x}{x}' 	# use incorrect and gate output
		else:
			q_gate = f'  and  q{x}(qo{x}' 	# initialize Verilog gate

		num = x 							# copy x to num so we can do math on it
		p_gate_in = ''						# for constructing gate inputs
		q_gate_in = ''						# for constructing gate inputs		

		### iterate through the Boolean variables to construct gate and expressions
		### have to reverse index the bools because we are stripping off the least-significant bits
		### add semantic bugs randomly
		for ii in range(len(bools)):

			### Randomly introduce bug to a product term
			### 0 means mess up p complement
			### 1 means mess up q complement
			### 2 means choose wrong bool variable
			p_complement_bug = random.randint(0, 32) 
			q_complement_bug = random.randint(0, 32)

			if p_complement_bug > 0: # no bug
				if num % 2 == 1:
					p_gate_in = f', {bools[3-ii]}' + p_gate_in
				else:
					p_gate_in = f', {not_bools[3-ii]}' + p_gate_in
			else:				# bug
				if num % 2 == 0:
					p_gate_in = f', {bools[3-ii]}' + p_gate_in
				else:
					p_gate_in = f', {not_bools[3-ii]}' + p_gate_in

			if q_complement_bug > 0: # no bug
				if num % 2 == 1:
					q_gate_in = f', {bools[3-ii]}' + q_gate_in
				else:
					q_gate_in = f', {not_bools[3-ii]}' + q_gate_in
			else:				# bug
				if num % 2 == 0:
					q_gate_in = f', {bools[3-ii]}' + q_gate_in
				else:
					q_gate_in = f', {not_bools[3-ii]}' + q_gate_in

			num //= 2

		syntax_bug = random.randint(0,10)
		if syntax_bug == 0:
			p_gate = p_gate + p_gate_in + ')\n'
		elif syntax_bug == 1:
			p_gate = p_gate + p_gate_in + ';\n'
		else:
			p_gate = p_gate + p_gate_in + ');\n'

		syntax_bug = random.randint(0,10)
		if syntax_bug == 0:
			q_gate = q_gate + q_gate_in + ')\n'
		elif syntax_bug == 1:
			q_gate = q_gate + q_gate_in + ';\n'
		else:
			q_gate = q_gate + q_gate_in + ');\n'

		if x in p_products:
			p_gates += p_gate
		if x in q_products:
			q_gates += q_gate

	p_or = '  or   op('
	q_or = '  or   oq('
	if random.randint(0,1):
		p_or += 'pout'
		q_or += 'pout'
	else:
		p_or += 'qout'
		q_or += 'qout'

	for x in range(len(p_products)):
		p_or += f', po{p_products[x]}'
	p_or += ');\n'

	for x in range(len(q_products)):
		q_or += f', po{q_products[x]}'
	q_or += ');\n'

	postlude = '\nendmodule // comparator\n'

	comparator = preamble + not_gates + wires + p_gates + p_or + q_gates + q_or + postlude

	data["params"]["_workspace_files"] = [
	{
			"name" : "comparator1.v", "contents" : comparator
		}
	]


	data["correct_answers"]["num_chars_input"] = 21
	data["correct_answers"]["filename"] = "comparator1"

	return data