import random

def generate(data):
	output = [] # will use this to construct the output that will be compared with the verilog output

	output.append("0x00000100")
	output.append("0x000000fe")
	output.append("0x00000055")
	output.append("0x000000ff")
	output.append("0xffffffff")
	output.append("0x00000055")
	output.append("0x00000000")
	output.append("0x00000005")
	output.append("0x000000fa")
	output.append("0x00007f00")

	data["correct_answers"]["output"] = output
	data["correct_answers"]["num_chars_input"] = 1
	data["correct_answers"]["filename"] = 'arith_machine'

	return data