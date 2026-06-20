import random
from itertools import product


def generate(data):
	# Generate a random 2-input truth table with 4 rows that correspond to 
	# different logic expressions
	S = ['0', '1', '1', '0', '1', '0', '0', '1']
	Cout = ['0', '0', '0', '1', '0', '1', '1', '1']

	output = [] # will use this to construct the output that will be compared with the verilog output

	# Generate possible combos for inputs for each control signal 
	for x in range(8):
		in_bin = '{0:03b}'.format(x)    # turn x into a 2-bit binary number

		test = "inputs = " + in_bin[0] + " " + in_bin[1] + " " + in_bin[2] + "  outputs = " + S[x] + " " + Cout[x] + "   "
		output.append(test)

	# desired output sequence must go in data["correct_answers"]["output"]
	# should look something like
	# A=0 B=0 Control=00 Out=0 
	# A=0 B=1 Control=00 Out=1 
	data["correct_answers"]["output"] = output

	# num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
	data["correct_answers"]["num_chars_input"] = 16
	data["correct_answers"]["filename"] = "sc2_block"

	return data