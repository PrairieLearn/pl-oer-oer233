import random

def generate(data):
	output = [] # will use this to construct the output that will be compared with the verilog output

	output.append("I3I2I1I0 = 0000 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 0001 O1O0 = 00 valid = 1")
	output.append("I3I2I1I0 = 0010 O1O0 = 01 valid = 1")
	output.append("I3I2I1I0 = 0011 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 0100 O1O0 = 10 valid = 1")
	output.append("I3I2I1I0 = 0101 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 0110 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 0111 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 1000 O1O0 = 11 valid = 1")
	output.append("I3I2I1I0 = 1001 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 1010 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 1011 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 1100 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 1101 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 1110 O1O0 = 00 valid = 0")
	output.append("I3I2I1I0 = 1111 O1O0 = 00 valid = 0")

	data["correct_answers"]["output"] = output

	# num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
	data["correct_answers"]["num_chars_input"] = 16
	data["correct_answers"]["filename"] = "encoder"

	return data