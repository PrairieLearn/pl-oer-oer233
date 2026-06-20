import true_false_template.server as template

def generate(data):

    questions = [
	    ["While it is generally against calling conventions, calling a function and then reading from that function's stack frame after it has returned will not cause an exception.", True, "The machine permits you to do this, but you almost never should."],
	    ["In C, it is okay to allocate a data structure on your stack and then pass a pointer to it to a function that you call.", True, "While allocating function is still on the stack, it is okay for other functions to reference the stack allocated object, but make sure that the data structure isn't returned from the function."],
	    ["It is never within the calling conventions to allocate a data structure on the stack and return a pointer to it.", True, "When you return from the function all of its automatically allocated memory is reclaimed and will be reused in future function calls so you shouldn't return such objects."]
	            ]

    #   Generates a true_false question using the questions in info.json
    #   Stores rendered template in data["params"]["question"]
    template.generate(data, questions)