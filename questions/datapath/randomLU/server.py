import random
from itertools import product

def generate(data):
	# Generate a random 2-input truth table with 4 rows that correspond to 
	# different logic expressions
	LOGIC_EXPRS = ["OR", "AND", "XOR", "NOR", "NAND"]
	random.shuffle(LOGIC_EXPRS)

	# Generate random data and control inputs
	A = random.randint(0,15)

	B = random.randint(0,15)
	data["params"]["A"] = "{0:04b}".format(A)
	data["params"]["B"] = "{0:04b}".format(B)

	S = random.randint(0,3)
	data["params"]["S0"] = str(S & 1)
	data["params"]["S1"] = str((S & 2)>>1)

	# send operations to HTML to generate LU diagram
	for x in range(4):
		gate = LOGIC_EXPRS[x]
		data["params"][f"op{x}"] = gate

	if LOGIC_EXPRS[S] == "OR":
		out = "{0:04b}".format(A | B)
	elif LOGIC_EXPRS[S] == "AND":
		out = "{0:04b}".format(A & B)
	elif LOGIC_EXPRS[S] == "XOR":
		out = "{0:04b}".format(A ^ B)
	elif LOGIC_EXPRS[S] == "NOR":
		out = "{0:04b}".format(~(A | B) & 15)
	else:
		out = "{0:04b}".format(~(A & B) & 15)

	data["correct_answers"]["out"] = out

	return data