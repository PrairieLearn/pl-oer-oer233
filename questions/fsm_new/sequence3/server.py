import random

def generate(data):
	length = 3

	# generate target sequence
	sequence = ''
	for ii in range(length):
		sequence += str(random.randint(0,1))
	data['params']['sequence'] = sequence

	nodes = {}
	current = "null"
	nodes["null"] = {"label": "null", "innerLabel": "0", "transitions": []}
	for ii in range(length):
		if current == "null":
			detected = ''
		else:
			detected = current
		transitions = []

		next_state = ''
		if detected + '0' == sequence[0:ii+1]:
			next_state = detected + '0'
			transitions.append({"to": next_state, "label": "i'"})
			transitions.append({"to": find_next(detected, '1', sequence), "label": "i"})
		else:
			next_state = detected + '1'
			transitions.append({"to": find_next(detected, '0', sequence), "label": "i'"})
			transitions.append({"to": next_state, "label": "i"})

		if next_state == sequence:
			out = "1"
		else:
			out = "0"
		nodes[current]["transitions"] = transitions
		nodes[next_state] = {"label": next_state, "innerLabel": out, "transitions": []}

		current = next_state

	transitions = []
	transitions.append({"to": find_next(current[1:], '0', sequence), "label": "i'"})
	transitions.append({"to": find_next(current[1:], '1', sequence), "label": "i"})

	nodes[current]["transitions"] = transitions

	data['correct_answers']['q'] = {"start": "null", "nodes": nodes}

def find_next(detected, bit, sequence):
	length = len(detected) + 1
	if detected + bit == sequence[:length]:
		return detected + bit
	elif length == 1:
		return "null"
	else:
		return find_next(detected[1:], bit, sequence)
