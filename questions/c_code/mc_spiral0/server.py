import random 
import string
import math
from random import choice

def generate(data): 

	prompts = [
		"int f();",
		"int *f();",
		"int **f();", 
		"int *f[];",
		"int (*f)[];"
	]

	correct_answers = ["f is a function that takes no arguments and returns an integer.", 
	"f is a function that takes no arguments and returns a pointer to an integer.",
	"f is a function that takes no arguments and returns a pointer to a pointer to an integer.",
	"f is an array of pointers to integers.",
	"f is a pointer to an array of integers."]

	wrong_answers = [
		[
			"f is an array of integers.", 
			"f is a function that takes an integer as an argument and does not return a value.", 
			"f is a pointer to a function that takes no arguments and returns an integer.", 
			"f is an integer.", 
			"f is a pointer to an integer.", 
			"None of the other answers"
		],
		[
			"f is a pointer to an array of integers.", 
			"f is an array of pointers to integers.", 
			"f is a function that takes a pointer to an integer as an argument and does not return a value.", 
			"f is a pointer to a function that takes no arguments and returns an integer.", 
			"f is a pointer to an integer.", 
			"f is a function that takes no arguments and returns an integer.", 
			"None of the other answers"
		],
		[
			"f is a pointer to a pointer to an array of integers.", 
			"f is an array of pointers to integers.", 
			"f is a pointer to a function that takes a pointer to an integer as an argument and does not return a value.", 
			"f is a pointer to a function that takes no arguments and returns a pointer to an integer.", 
			"f is a pointer to a pointer to an integer.", 
			"f is a pointer to a pointer to a function that takes no arguments and returns an integer.", 
			"None of the other answers"
		],
		[
			"f is an array of integers.", 
			"f is a pointer to an array of integers.", 
			"f is a function that takes no arguments and returns a pointer to an integer.", 
			"f is a pointer to a function that takes no arguments and returns an integer.", 
			"f is a pointer to an integer.", 
			"f is a function that takes no arguments and returns an integer.", 
			"None of the other answers"
		],
		[
			"f is an array of integers.", 
			"f is an array of pointers to integers.", 
			"f is a function that takes no arguments and returns a pointer to an integer.", 
			"f is a pointer to a function that takes no arguments and returns an integer.", 
			"f is a pointer to an integer.", 
			"f is a function that takes no arguments and returns an integer.", 
			"None of the other answers"
		],
	]

	feedback_image = [
		"joiafuoiasjo.png",
		"goisfioasfio.png",
		"bojsoaoiofs.png",
		"doioaioduf9s.png",
		"amoidoaos.png"
	]

	choice = random.randint(0,4)

	data['params']['declaration'] = prompts[choice]
	data['params']['correct'] = correct_answers[choice]
	data['params']['feedback_image'] = feedback_image[choice]

	distractors = random.sample(wrong_answers[choice], 4)

	data['params']['incorrect0'] = distractors[0]
	data['params']['incorrect1'] = distractors[1]
	data['params']['incorrect2'] = distractors[2]
	data['params']['incorrect3'] = distractors[3]



	return data 
