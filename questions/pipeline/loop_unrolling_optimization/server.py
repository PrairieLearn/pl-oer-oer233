NUM_INSTS = 9
NUM_CYCLES = 17

def generate(data):

	with open(f'feedback.txt', 'r', encoding='utf-8') as file:
	    data["params"]["feedback"] = file.read()

	with open(f'naive.txt', 'r', encoding='utf-8') as file:
	    data["params"]["naive"] = file.read()

	with open(f'smart.txt', 'r', encoding='utf-8') as file:
	    data["params"]["smart"] = file.read()

	data["correct_answers"]["cycles"] = 55

	data['params']['num_stages'] = 5

def grade(data):
	data["score"] = 1
	data['partial_scores']['improved_cycles'] = {'score': None}
