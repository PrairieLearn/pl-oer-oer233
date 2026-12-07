import random

def modD(inG, inH):
	if inG == 0:
		if inH == 0:
			return 1, 0
		else:
			return 1, 1
	else:
		if inH == 0:
			return 0, 1
		else:
			return 0, 1

def modE(inM, inN, inO):
	if inM == 0:
		if inN == 0:
			if inO == 0:
				return 1
			else:
				return 0
		else:
			if inO == 0:
				return 1
			else:
				return 1
	else:
		if inN == 0:
			if inO == 0:
				return 0
			else:
				return 1
		else:
			if inO == 0:
				return 0
			else:
				return 1

def modF(inJ, inK, inL):
	if inJ == 0:
		if inK == 0:
			if inL == 0:
				return 1, 0
			else:
				return 0, 0
		else:
			if inL == 0:
				return 0, 1
			else:
				return 1, 1
	else:
		if inK == 0:
			if inL == 0:
				return 1, 1
			else:
				return 0, 1
		else:
			if inL == 0:
				return 1, 0
			else:
				return 0, 1

def int2bin(n):
	x = (n >> 2) & 1
	y = (n >> 1) & 1
	z = n & 1
	return x, y, z

def generate(data):
	Uout = []
	Wout = []
	for minterm in range(4):
		X, G, H = int2bin(minterm)
		U, W = modD(G, H)
		Uout.append(U)
		Wout.append(W)

	data["correct_answers"]["modD"] = f"{str(Uout)}, {str(Wout)}"

	Vout = []
	for minterm in range(8):
		M, N, O = int2bin(minterm)
		Vout.append(modE(M, N, O))

	data["correct_answers"]["modE"] = str(Vout)

	Sout = []
	Tout = []
	for minterm in range(8):
		J, K, L = int2bin(minterm)
		S, T = modF(J, K, L)
		Sout.append(S)
		Tout.append(T)

	data["correct_answers"]["modF"] = f"{str(Sout)}, {str(Tout)}"

	circ = random.randint(0,7)

	data["params"]["filename"] = f'modular{circ}.png'

	if circ < 4:
		data['params']['table1'] = 'answers-name="modD" input-name="[G, H]" output-name="[U, W]"'
		data['params']['table2'] = 'answers-name="modE" input-name="[M, N, O]" output-name="[V]"'
	elif circ < 8:
		data['params']['table1'] = 'answers-name="modE" input-name="[M, N, O]" output-name="[V]"'
		data['params']['table2'] = 'answers-name="modF" input-name="[J, K, L]" output-name="[S, T]"'
	else:
		data['params']['table1'] = 'answers-name="modD" input-name="[G, H]" output-name="[U, W]"'
		data['params']['table2'] = 'answers-name="modF" input-name="[J, K, L]" output-name="[S, T]"'


	outputs = []

	for minterm in range(8):
		A, B, C = int2bin(minterm)
		X, Y = simulate(circ, A, B, C)
		outputs.append(f'inputs = {A} {B} {C}  outputs = {X} {Y}  ')

	data["correct_answers"]["num_chars_input"] = 16
	data["correct_answers"]["filename"] = "modular"
	data["correct_answers"]["output"] = outputs
	return data

def simulate(circ, A, B, C):

	if circ == 0:
		t1, t2 = modD(A, B)
		t3 = modE(t1, C, B)
		X, Y = modD(t3, t2)
	elif circ == 1:
		t1, t2 = modD(A, B)
		X, t3 = modD(t1, C)
		Y = modE(t3, t2, C)
	elif circ == 2:
		t1 = modE(A, B, C)
		t2, t3 = modD(t1, C)
		t4, Y = modD(t3, t1)
		X = t2 | t4
	elif circ == 3:
		t1 = modE(A, B, C)
		t2, t3 = modD(t1, C)
		Y = modE(t2, t3, t1)
		X = t2
	elif circ == 4:
		t1 = modE(A, B, C)
		t2, t3 = modF(A, t1, C)
		t4, Y = modF(t2, t3, t1)
		X = A | t4
	elif circ == 5:
		t1, t2 = modF(A, B, C)
		t3 = modE(t1, t2, C)
		t4, Y = modF(t1, t3, t2)
		X = t1 & t4
	elif circ == 6:
		t1, t2 = modF(A, B, C)
		t3, t4 = modF(t1, t2, C)
		Y = modE(t1, t3, t4)
		X = A | t3
	elif circ == 7:
		t1 = modE(A, B, C)
		t2, t3 = modF(A, t1, C)
		Y = modE(t2, t3, t1)
		X = t2
	elif circ == 8:
		t1, t2 = modD(A, B)
		t3, t4 = modF(A, t2, C)
		Y, t5 = modD(t4, t1)
		X = t3 & t5
	elif circ == 9:
		t1, t2 = modD(A, B)
		t3, t4 = modD(t1, C)
		t5, Y = modF(t4, t2, C)
		X = t3 | t5
	elif circ == 10:
		t1, t2 = modF(A, B, C)
		t3, t4 = modD(t1, t2)
		t5, Y = modF(t4, t2, C)
		X = t3 | t5
	elif circ == 11:
		t1, t2 = modF(A, B, C)
		t3, t4 = modF(A, t1, t2)
		t5, Y = modD(t4, C)
		X = t3 & t5

	return X, Y