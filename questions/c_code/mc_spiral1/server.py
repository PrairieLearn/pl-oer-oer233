import random 
import string
import math
from random import choice

def generate(data): 

	prompts = [
		"int (*f[])[];",
		"int *(*f)();",
		"int *(*f)[];", 
		"int (*f())();"
	]

	correct_answers = [
		"f is an array of pointers to arrays of ints.", 
		"f is a pointer to a function that takes no arguments and returns a pointer to an integer.",
		"f is a pointer to an array of pointers to integers.",
		"f is a function that takes no arguments and returns a pointer to a function that takes no arguments and returns an integer."
	]

	wrong_answers = [
		[
			"f is an array of integers.", 
			"f is an array of pointers to integers.", 
			"f is a pointer to an array of arrays of integers.", 
			"f is an array of pointers to functions that take no arguments and return an integer.", 
			"f is a pointer to a function that takes an array as an argument and returns an integer.", 
			"f is a function that takes an array as an argument and returns a pointer to an integer.", 
			"None of the other answers"
		],
		[
			"f is a pointer to a pointer to an array of integers.", 
			"f is a pointer to an array of pointers to integers.", 
			"f is a function that takes a pointer to an integer as an argument and does not return a value.", 
			"f is a function that takes no arguments and returns a pointer to an integer.", 
			"f is a pointer to a function that takes no arguments and returns an integer.", 
			"f is a function that takes no arguments and returns a pointer to a pointer to an integer.", 
			"f is a function that takes no arguments and returns an integer.", 
			"None of the other answers", 
			"f is a pointer to a function that takes no arguments and returns a pointer to a function that takes no arguments and returns a pointer to an integer."
		],
		[
			"f is a pointer to an array of integers.", 
			"f is a function that takes no arguments and returns a pointer to a pointer to an integer.", 
			"f is a function that takes no arguments and returns a pointer to an array of integers.", 
			"f is a pointer to a function that takes no arguments and returns a pointer to an integer.", 
			"f is a pointer to a pointer to an integer.", 
			"f is an array of pointers to pointers to integers.", 
			"f is a pointer to a pointer to an array of integers.", 
			"None of the other answers"
		],
		[
			"f is a pointer to a function that takes no arguments and returns a pointer to an integer.", 
			"f is a pointer to a pointer to an array of integers.", 
			"f is a pointer to an array of pointers to integers.", 
			"f is a function that takes a pointer to an integer as an argument and does not return a value.", 
			"f is a function that takes no arguments and returns a pointer to an integer.", 
			"f is a pointer to a function that takes no arguments and returns an integer.", 
			"f is a function that takes no arguments and returns a pointer to a pointer to an integer.", 
			"f is a function that takes no arguments and returns an integer.", 
			"None of the other answers"
		]
	]

	feedback_image = [
		"loiafoijalao.png",
		"kaofioaioao.png",
		"foaoasjoiio.png",
		"hoaoifiojaooa.png"
	]

	choice = random.randint(0,3)

	data['params']['declaration'] = prompts[choice]
	data['params']['correct'] = correct_answers[choice]
	data['params']['feedback_image'] = feedback_image[choice]

	distractors = random.sample(wrong_answers[choice], 4)

	data['params']['incorrect0'] = distractors[0]
	data['params']['incorrect1'] = distractors[1]
	data['params']['incorrect2'] = distractors[2]
	data['params']['incorrect3'] = distractors[3]



	return data 
