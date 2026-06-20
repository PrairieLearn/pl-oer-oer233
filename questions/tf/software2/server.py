import true_false_template.server as template

def generate(data):

    questions = [
	    ["A linker is the part of an operating system that copies a program into memory, initializes its stack, and calls the main function.", False, "The loader does those jobs."],
	    ["The loader is the first step in the linking process, where all of the object files are loaded from the disk and assigned locations in memory.", False, "A loader is the part of an operating system that copies a program into memory, initializes its stack, and calls the main function."],
	    ["One of the jobs of the linker is to decide the location in memory (i.e., at what address) where each function should reside.", True, "Yes, and after the linker has placed all of the memory, it makes sure that all of the references refer to the correct locations."], 
	    ["Linking allows a programmer to use code for which the programmer doesn't have the original source code in their programs.", True, "Yes.  We typically refer to such code as libraries and the linker can link to binary versions of these assets."]
	            ]

    #   Generates a true_false question using the questions in info.json
    #   Stores rendered template in data["params"]["question"]
    template.generate(data, questions)