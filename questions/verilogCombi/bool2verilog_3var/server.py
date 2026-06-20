import random

def generate(data):

	# Generate a random 4-input truth table with 4 rows that equal 1

	output = [] # will use this to construct the output that will be compared with the verilog output
	variables = ['x', 'y', 'z']

	#pick two random minterms from Boolean expression
	minterm0 = random.randint(0,7) # pick minterm
	minterm1 = minterm0            # pick other, different minterm
	while minterm1 == minterm0:
		minterm1 = random.randint(0,7)

	# Generate Boolean expression to give student
	# format is binary string to parse
	minterm0_bin = '{0:03b}'.format(minterm0)
	minterm1_bin = '{0:03b}'.format(minterm1)

	minterm0_bool = ""
	minterm1_bool = ""

	for x in range(3):
		if minterm0_bin[x] == "0":
			minterm0_bool = minterm0_bool + variables[x] + "'"
		else:
			minterm0_bool = minterm0_bool + variables[x]
		if minterm1_bin[x] == "0":
			minterm1_bool = minterm1_bool + variables[x] + "'"
		else:
			minterm1_bool = minterm1_bool + variables[x]

	bool_exp = "out = " + minterm0_bool + "+" + minterm1_bool

	# send Boolean expression to html
	data["params"]["bool_exp"] = bool_exp

	# Generate verilog output test case
	# 3 input variables, so 8 test cases
	for x in range(8):
		in_bin = '{0:03b}'.format(x)    # turn x into a 2-bit binary number

		# set selected minterm rows to 1
		out_bin = str(0)
		if (x == minterm0) or (x == minterm1):
			out_bin = str(1)

		# construct output string for test case
		test = "inputs = " + in_bin[0] + " " + in_bin[1] + " " + in_bin[2] + "  outputs = " + out_bin + "   "
		output.append(test)

	# desired output sequence must go in data["correct_answers"]["output"]
	# should look something like
	# inputs = 0 0  outputs = 0   
	# inputs = 0 1  outputs = 1   
	# will look different depending on the number of inputs, look at verilog output to verify exact format
	# there will be two spaces after each "inputs = xxxx"
	# there will be three space after each "outputs = x"
	data["correct_answers"]["output"] = output

	# num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
	data["correct_answers"]["num_chars_input"] = 16

	return data