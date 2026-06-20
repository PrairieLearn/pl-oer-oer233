from random import randint

def generate(data):
	# converted to python from questions/mux/server.js

	num_selects = 1
	num_inputs = 2

	port_width = num_selects + randint(2,4)
	max_num = 2 ** port_width - 1
	a = bin(randint(0, max_num))[2:].zfill(port_width)
	b = bin(randint(0, max_num))[2:].zfill(port_width)

	while a == b:
		b = bin(randint(0, max_num))[2:].zfill(port_width)

	select = randint(0, num_inputs - 1)
	output = b if select else a
	
	data['params']['a'] = a
	data['params']['b'] = b
	data['params']['select'] = select
	data['params']['port_width'] = port_width

	data['correct_answers']['output'] = output
