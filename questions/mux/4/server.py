from random import randint

def generate(data):
	# converted to python from questions/mux/server.js

	num_selects = 2
	num_inputs = 4

	port_width = num_selects + randint(2,4)
	max_num = 2 ** port_width - 1

	inputs = []
	for i in range(num_inputs):
		new_num = bin(randint(0, max_num))[2:].zfill(port_width)
		
		while new_num in inputs:
			new_num = bin(randint(0, max_num))[2:].zfill(port_width)

		inputs.append(new_num)

	select = randint(0, num_inputs - 1)
	select_bin = bin(select)[2:].zfill(num_selects)
	output = inputs[select]
	
	data['params']['a'], data['params']['b'], data['params']['c'], data['params']['d'] = inputs
	data['params']['select0'] = select_bin[1]
	data['params']['select1'] = select_bin[0]
	data['params']['port_width'] = port_width
	data['params']['decimal'] = 2*int(select_bin[0]) + int(select_bin[1])

	data['correct_answers']['output'] = output
