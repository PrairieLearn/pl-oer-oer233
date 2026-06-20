import random

def generate(data):

	# Generate a random 4-input truth table with 4 rows that equal 1

	output = [] # will use this to construct the output that will be compared with the verilog output
	output_display = '[' # Use this to construct displayed truth table

	# number of test cases that will be 1, assuming I didn't screw up
	num_1_cases = 4

	# 4 input variables, so 16 test cases
	for x in range(16):
		in_bin = '{0:04b}'.format(x)    # turn x into a 4-bit binary number
		out_bin = str(0)                # set output to 0

		# check if number of remaining test cases that will be 1 is >0
		if num_1_cases > 0:
			# if the number of remaining test cases that will be 1 is the same as the number of remaining test cases, set out to 1
			if (num_1_cases == 4 and x == 12) or (num_1_cases == 3 and x == 13) or (num_1_cases == 2 and x == 14) or (num_1_cases == 1 and x == 15):
				out_bin = str(1)
				num_1_cases -= 1
			else:
				# 1 in 3 chance of setting test case to 1 if there are test cases remaining to be 1
				set = random.randint(0,2)
				if set == 0:
					out_bin = str(1)
					num_1_cases -= 1

		# construct output string for test case
		test = "inputs = " + in_bin + "  outputs = " + out_bin + "   "
		output_display += out_bin
		if x < 15:
			 output_display += ","
		output.append(test)


	output_display += "]"
	data["correct_answers"]["tt"] = output_display
	# desired output sequence must go in data["correct_answers"]["output"]
	# should look something like
	# inputs = 0000  outputs = 0   
	# inputs = 0001  outputs = 1
	# will look different depending on the number of inputs, look at verilog output to verify exact format
	# there will be two spaces after each "inputs = xxxx"
	# there will be three space after each "outputs = x"
	data["correct_answers"]["output"] = output
	data["correct_answers"]["filename"] = 'tt'

	# num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
	data["correct_answers"]["num_chars_input"] = 14

	return data