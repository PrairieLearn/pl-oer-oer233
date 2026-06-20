import true_false_template.server as template

def generate(data):

    questions = [
	    ["The text segment of an object file contains the human-readable assembly language code for use by a debugger.", False, "The text segment contains the instructions that make up the program."],
	    ["The text segment of an object file contains the machine language representation of the program's instructions.", True, "That is exactly what it is."],
	    ["The data segment of an object file contains the binary representation of the program's global data, stack segment, and heap.", False, "The data segment only holds the initialized global data.  The stack and heap begin empty."],
	    ["The static data segment of an object file contains the size of the stack frames for all of the functions in the compiled/assembled source file.", False, "The static data segment contains the global data variables which can be allocated to memory locations at compile time."],
	    ["The static data segment of an object file contains variables that are allocated for the whole life of the program.", True, "That is exactly what it is.  These are also called global variables."]
	            ]

    #   Generates a true_false question using the questions in info.json
    #   Stores rendered template in data["params"]["question"]
    template.generate(data, questions)