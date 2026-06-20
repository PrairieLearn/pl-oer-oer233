import random
import string
from copy import copy

mul = 'mul  $14, $13, $20\n'
addi = 'addi $14, $14, $4\n'
sub = 'sub  $15, $14, $15\n'
xor = 'xor  $12, $15, $8\n'
add = 'add  $18, $19, $20\n'

elements = [mul, addi, sub, xor, add]

rand_addr = random.randrange(1073741824) * 4

def generate(data):
	# randomize instruction order
	problem_arr = copy(elements)
	random.shuffle(problem_arr)

	ans = rand_addr
	while ans == rand_addr:
		# randomly pick one instruction
		instruction = random.choice(elements)
		prompt_instruction = instruction.split(' ')[0]

		inst_index = problem_arr.index(instruction)
		ans = inst_index * 4 + rand_addr

	# concat problem
	problem = ''.join(problem_arr)

	# properties
	data["params"]["start_addr"] = hex(rand_addr)
	data["params"]["instructions"] = problem
	data["params"]["prompt"] = prompt_instruction
	data["params"]["inst_index"] = inst_index
	data["correct_answers"]["ans"] = hex(ans)