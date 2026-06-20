import random
from itertools import product

LOGIC_EXPRS = [
	("OR", lambda x, y: x | y),
	("AND", lambda x, y: x & y),
	("XOR", lambda x, y: x ^ y),
	("NOR", lambda x, y: not (x | y)),
	("NAND", lambda x, y: not (x & y)),
	("NOT", lambda x, y: not x),
]

def generate(data):
	# Generate a random 2-input truth table with 4 rows that correspond to 
	# different logic expressions
	random_arr = list(range(len(LOGIC_EXPRS)))
	random.shuffle(random_arr)

	output = [] # will use this to construct the output that will be compared with the verilog output

	# Generate possible combos for inputs for each control signal 
	AB_inputs = list(product([0, 1], repeat = 2))

	# 4 control signals, 4 cases for each signal, so 16 cases
	for i, x in enumerate(random_arr[:4]):
		logic_str = LOGIC_EXPRS[x][0]
		logic_op = LOGIC_EXPRS[x][1]
		ctrl_bin = '{0:02b}'.format(i)
		op_string = f"A {logic_str} B" if logic_str != "NOT" else "NOT A"

		create_output_str = lambda A, B: f"A={A} B={B} Control={ctrl_bin} Out={int(logic_op(A, B))}"
		output.extend([create_output_str(A, B) for (A, B) in AB_inputs])

		# send operation to HTML
		data["params"][f"op{i}"] = op_string

	# desired output sequence must go in data["correct_answers"]["output"]
	# should look something like
	# A=0 B=0 Control=00 Out=0 
	# A=0 B=1 Control=00 Out=1 
	data["correct_answers"]["output"] = output

	# num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
	data["correct_answers"]["num_chars_input"] = 19
	data["correct_answers"]["filename"] = "lu"

	return data