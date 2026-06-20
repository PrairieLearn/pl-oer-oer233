import random

def generate(data):
	offset = random.randint(4,8)
	index = random.randint(0,9)
	if index == 0:
		log2_assoc = random.randint(4,9)
	else:
		log2_assoc = random.randint(0,3)
	tag = 32 - offset - index

	numsets = 2**index
	blocksize = 2**offset
	associativity = 2**log2_assoc
	numblocks = numsets * associativity
	cachesize = numblocks * blocksize

	assoc_str = ''
	if index == 0:
		assoc_str = 'fully associative '
	elif associativity == 1:
		assoc_str = 'direct-mapped '
	else:
		assoc_str = f'{associativity}-way set-associative '

	size_str=''
	if cachesize > 1024:
		size_str = f'{cachesize//1024}KB'
	else:
		size_str = f'{cachesize}B'

	set_str = ''
	if index == 0:
		set_str = f'1 set of'
	else:
		set_str = f'{numsets} sets of'

	prompts = [f'Given a cache with {set_str} blocks of {blocksize} bytes, how many bits of the address are allocated to the cache components below?',
			f'Given a {assoc_str} {size_str} cache with {blocksize} byte blocks, how many bits of the address are allocated to the cache components below?',
			f'Given a {assoc_str} cache consisting of {numblocks}, {blocksize}B blocks, how many bits of the address are allocated to the cache components below?',
			f'Given a {assoc_str} {size_str} cache that has {numblocks} blocks, how many bits of the address are allocated to the cache components below?',
			f'Given a {assoc_str} cache with {set_str} {blocksize} byte blocks, how many bits of the address are allocated to the cache components below?'
	]

	prompt = random.choice(prompts)
	data['params']['prompt'] = prompt
	data['correct_answers']['tag'] = str(tag)
	data['correct_answers']['index'] = str(index)
	data['correct_answers']['offset'] = str(offset)