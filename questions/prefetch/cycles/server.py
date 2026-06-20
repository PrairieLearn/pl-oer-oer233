import random
import string
import math

def generate(data):
	data_size = 4 #code currently hardcoded to float, change if the data type is variable

	offset_bits = random.randint(4,6)
	block_size = 2**offset_bits
	data["params"]["block_size"] = block_size

	index_bits = random.randint(4,6)
	num_sets = 2**index_bits
	data["params"]["num_sets"] = num_sets

	num_elements_per_block = block_size//data_size
	# pick a number less than one cache block
	data["params"]["a"] = random.randint(1, num_elements_per_block - 1)

	# pick a number between 28 iterations and 1/2 the cache size ahead
	blocks_2 = 200 // 6
	blocks_8 = max(num_elements_per_block * num_sets // 4, 40)
	data["params"]["b"] = random.randint(blocks_2, blocks_8)

	# pick a number exactly one full cache ahead
	data["params"]["c"] = num_elements_per_block * num_sets

	# pick a exactly 1 cache block ahead
	distract0 = num_elements_per_block

	# pick a number bigger than the size of the cache
	distract1 = random.randint((num_elements_per_block * num_sets) + 1, num_elements_per_block * num_sets * 2)

	pick_distract = random.randint(0,1)
	if pick_distract == 0:
		data["params"]["d"] = distract0
	else:
		data["params"]["d"] = distract1

	return data