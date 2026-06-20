from random import randint

def generate(data):
	# translated to python from questions/logicunit/server.js
	inputs = [randint(0,1), randint(0,1)]
	control = randint(0,3)
	funcs = ['AND', 'OR', 'NOR', 'XOR']
	functions = [lambda a, b: a and b, lambda a, b: a or b, lambda a, b: not (a or b), lambda a, b: not b if a else b]

	output = 1 if functions[control](inputs[0], inputs[1]) else 0
	control_bits = bin(control)[2:].zfill(2)

	data['params']['a'] = inputs[0]
	data['params']['b'] = inputs[1]
	data['params']['control0'] = control_bits[1]
	data['params']['control1'] = control_bits[0]
	data['params']['decimal']  =2*int(control_bits[0]) + int(control_bits[1])
	data['params']['function'] = funcs[control]

	data['correct_answers']['output'] = str(output)
