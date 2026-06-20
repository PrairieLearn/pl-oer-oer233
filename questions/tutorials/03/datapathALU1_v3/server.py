import random

def generate(data):
	# Generate a random 2-input truth table with 4 rows that correspond to 
	# different logic expressions


	a = random.randint(0,1)
	b = random.randint(0,1)
	cin = random.randint(0,1)

	data['params']['a'] = a
	data['params']['b'] = b
	data['params']['cin'] = cin

	control2 = random.randint(0,1)
	control1 = random.randint(0,1)
	control0 = random.randint(0,1)

	data['params']['control2'] = control2
	data['params']['control1'] = control1
	data['params']['control0'] = control0

	if control0 == 0:
		adder = a + b + cin
	else:
		adder = a + (1 - b) + cin

	if adder == 0:
		fa_sum = 0
		carry_out = 0
	elif adder == 1:
		fa_sum = 1
		carry_out = 0
	elif adder == 2:
		fa_sum = 0
		carry_out = 1
	else:
		fa_sum = 1
		carry_out = 1

	if control0 == 0 and control1 == 0:
		lu_out = a & b
	elif control0 == 1 and control1 == 0:
		lu_out = a | b
	elif control0 == 0 and control1 == 1:
		lu_out = 1 - (a | b)
	else:
		lu_out = a ^ b

	if control2 == 0:
		out = fa_sum
	else:
		out = lu_out

	data['correct_answers']['sum'] = str(fa_sum)
	data['correct_answers']['lu'] = str(lu_out)
	data['correct_answers']['out'] = str(out)
	data['correct_answers']['carry_out'] = str(carry_out)

	return data