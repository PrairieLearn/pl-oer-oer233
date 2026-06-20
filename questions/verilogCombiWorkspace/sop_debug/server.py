import random

#############################################################################
### DISCLAIMER: This code is super janky and is more a proof of concept   ###
### than a desired way of implementing this problem. I'm working from my  ###
### limited knowledge of regex and string editing in Python. Someone with ###
### more knowledge of both could certainly make a more elegant solution   ###
#############################################################################

# All of the required declarations for this code
DECLARATIONS = ['  output  out;                               // output port\n',
'  input   a, b, c, d;                        // input ports\n',
'  wire    out_a1, out_a2, out_a3, out_a4;    // and gate outputs\n',
'  wire    not_a, not_b, not_c, not_d;        // not gate outputs\n' 
]

# Set of semantic errors to potentially inject
NA_GATES = {'correct':  '  not     na(not_a, a);\n', 
			'in_b':  '  not     na(not_a, b);\n', 
			'in_c':  '  not     na(not_a, c);\n',
			'in_d':  '  not     na(not_a, d);\n',
			'out_b':  '  not     na(not_b, a);\n',
			'out_c':  '  not     na(not_c, a);\n',
			'out_d':  '  not     na(not_d, a);\n'
			}

NB_GATES = {'correct':  '  not     nb(not_b, b);\n', 
			'in_a':  '  not     nb(not_b, a);\n', 
			'in_c':  '  not     nb(not_b, c);\n',
			'in_d':  '  not     nb(not_b, d);\n',
			'out_a':  '  not     nb(not_a, b);\n',
			'out_c':  '  not     nb(not_c, b);\n',
			'out_d':  '  not     nb(not_d, b);\n'}

NC_GATES = {'correct':  '  not     nc(not_c, c);\n', 
			'in_a':  '  not     nc(not_c, a);\n', 
			'in_b':  '  not     nc(not_c, b);\n',
			'in_d':  '  not     nc(not_c, d);\n',
			'out_a':  '  not     nc(not_a, c);\n',
			'out_b':  '  not     nc(not_b, c);\n',
			'out_d':  '  not     nc(not_d, c);\n'
			}

ND_GATES = {'correct':  '  not     nd(not_d, d);\n', 
			'in_a':  '  not     nd(not_d, a);\n', 
			'in_b':  '  not     nd(not_d, b);\n',
			'in_c':  '  not     nd(not_d, c);\n',
			'out_a':  '  not     nd(not_a, d);\n',
			'out_b':  '  not     nd(not_b, d);\n',
			'out_c':  '  not     nd(not_c, d);\n'
			}

OR_GATES = ['  or      o1(out_a1, out_a2, out_a3, out_a4);',
			'  or      o1(out, out_a1, out_a2, out_a3, out_a4;',
			'  or      o1(out, out_a1, out_a2, out_a3, out_a4)',
			'  or      o1(out out_a1 out_a2 out_a3 out_a4);'
			]


def generate(data):

	# variables to use for expressions
	bools = ['a', 'b', 'c', 'd']

	################################
	### GENERATE RANDOM PREAMBLE ###
	################################

	# Preamble is all of the boilerplate stuff such as module, port, and wire declarations
	# Add bugs of not declaring ports or wires
	module_def = '''module sop_circuit(out, a, b, c, d);

  // Port and wire declarations
'''

	# randomly remove one set of declarations
	exclude_declaration = random.randint(0,len(DECLARATIONS)-1)

	chosen_declarations = ''
	for x in range(len(DECLARATIONS)):
		if x != exclude_declaration:
			chosen_declarations += DECLARATIONS[x]


	# randomly generate not gate bugs
	# emphasis on semantic errors caused by copy-paste errors
	not_gates = '\n  // NOT gates to create complements for product terms\n'

	bug_variable = random.choice(bools)
	bug_inout = random.choice(['in', 'out'])
	key = bug_inout + '_' + bug_variable

	if key in NA_GATES:
		not_gates += NA_GATES[key]
	else:
		not_gates += NA_GATES['correct']

	if key in NB_GATES:
		not_gates += NB_GATES[key]
	else:
		not_gates += NB_GATES['correct']

	if key in NC_GATES:
		not_gates += NC_GATES[key]
	else:
		not_gates += NC_GATES['correct']

	if key in ND_GATES:
		not_gates += ND_GATES[key]
	else:
		not_gates += ND_GATES['correct']

	preamble = module_def + chosen_declarations + not_gates + '\n'

	###############################
	### GENERATE RANDOM CIRCUIT ###
	###############################
	# Choose random 4-input truth table with 4 rows that equal 1 and construct Verilog circuit

	# string for and gates in final Verilog code
	and_gates = '  // AND gates to create product terms\n'

	output = [] # will use this to construct the output for the Verilog autograder

	num_prod = 4 # number of test cases that will be 1
	num_bugs = 3 # maximum number of semantic bugs

	sop = ''
	# 4 input variables, so 16 test cases
	for x in range(16):
		# strings to create Verilog output for autograder
		in_bin = '{0:04b}'.format(x)    # turn x into a 4-bit binary number
		out_bin = str(0)                # set output to 0

		# set_flag will be used to keep track of whether a test case is supposed to output a 1. 
		# 0 means output of circuit should be 1, not 0 means output of circuit should be 0
		# default to outputting 0, randomly change later if needed
		# declaring here to avoid scope issues
		set_flag = 3 

		# construct AND gate with gate string
		gate = '' 


		# check if number of remaining test cases that will be 1 is >0
		if num_prod > 0:
			# if the number of remaining test cases that will be 1 is the same as the number of remaining test cases, set out to 1
			if num_prod == (16 - x):
				out_bin = str(1)
				num_prod -= 1
				set_flag= 0
			else:
				# 1 in 4 chance of setting test case to 1 if there are test cases remaining to be 1
				set_flag = random.randint(0,3)
				if set_flag == 0:
					out_bin = str(1)
					num_prod -= 1

			if set_flag == 0:
				prod = ''	# initialize product term for HTML
				gate = f'  and     a{4-num_prod}(out_a{4-num_prod}' 	# initialize Verilog gate
				num = x 	# copy x to num so we can do math on it
				gate_in = ''	# for constructing gate inputs

				### iterate through the Boolean variables to construct gate and expressions
				### have to reverse index the bools because we are stripping off the least-significant bits
				### add semantic bugs randomly
				for ii in range(4):

					### 1 in 5 chance of a randomly swapping a complement
					### 0 means introduce bug
					semantic_bug = 1
					if num_prod == 0 and num_bugs > 0:  # enforce bugs at the end if random quota not met
						semantic_bug = 0
					elif num_bugs > 0:					# if bugs still remaining, randomly choose to add one
						semantic_bug = random.randint(0, 4) 

					if semantic_bug > 0: # no bug
						if num % 2 == 1:
							prod = bools[3-ii] + prod
							gate_in = f', {bools[3-ii]}' + gate_in
						else:
							prod = bools[3-ii] + "'" + prod
							gate_in = f', not_{bools[3-ii]}' + gate_in
					else:				# bug
						num_bugs -= 1
						if num % 2 == 0:
							prod = bools[3-ii] + "'" + prod
							gate_in = f', {bools[3-ii]}' + gate_in
						else:
							prod = bools[3-ii] + prod
							gate_in = f', not_{bools[3-ii]}' + gate_in

					num //= 2

				if num_prod > 0:
					sop += prod + " + "
				else:
					sop += prod

				syntax_bug = random.randint(0,2)
				if syntax_bug == 0:
					gate = gate + gate_in + ')\n'
				else:
					gate = gate + gate_in + ');\n'

		# construct output string for test case
		test = "abcd = " + in_bin + "  outputs = " + out_bin
		and_gates += gate
		data['correct_answers'][f'out{in_bin}'] = out_bin
		output.append(test)

	################################
	### GENERATE RANDOM POSTLUDE ###
	################################

	or_gate = random.choice(OR_GATES)
	postlude = '\n  // OR gate to combine outputs of AND gates\n' + or_gate + '\nendmodule'

	#############################
	### EXPORT WORKSPACE FILE ###
	#############################

	### Comment for top of file so students have the spec in the .v
	spec = f'// Circuit implements the Boolean expression\n// f(a,b,c,d) = {sop}\n\n'

	module = spec + preamble + and_gates + postlude

	data["params"]["_workspace_files"] = [
	{
			"name" : "sop_circuit.v", "contents" : module
		}
	]

	##############################
	### EXPORT AUTOGRADER FILE ###
	##############################

	# desired output sequence must go in data["correct_answers"]["output"]
	# should look something like
	# inputs = 0000  outputs = 0   
	# inputs = 0001  outputs = 1
	# there will be two spaces after each "inputs = xxxx"

	data["correct_answers"]["output"] = output

	# num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
	data["correct_answers"]["num_chars_input"] = 12
	data["correct_answers"]["filename"] = "sop_circuit"

	#######################################
	### Send Boolean Expression to HTML ###
	#######################################

	data["params"]["expression"] = sop

	return data