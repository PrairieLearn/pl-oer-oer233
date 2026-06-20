import multiple_choice_template.server as template

def generate(data):

    questions = [
	    {
        "prompt": "Indicate which of the following statements is false, or, if they are all true, select 'All other statements are true'.",  
	    "trueAnswers": ["RISC machines were developed in the 1960's because their simple instructions made assembly programming simpler."],
        "falseAnswers": ["Advocates of RISC machines thought they'd achieve higher performance through higher clock frequencies.", "Advocates of CISC machines thought they'd achieve higher performance because their machines would get more done each cycle.", "A common differentiation between CISC and RISC machines is that many CISC machines permit retrieving instruction operands from memory.", "All above statements are true."]
        }, 
	    {
        "prompt": "Assembling is the step of the compilation process where:",  
	    "trueAnswers": ["assembly code is 'assembled' to produce machine code."],
        "falseAnswers": ["high-level language code is 'assembled' to produce assembly code.", "multiple object files are 'assembled' to create a single executable."]
        }, 
	    {
        "prompt": "Which of the following is NOT enabled by the linking step of compilation:",  
	    "trueAnswers": ["Communication through memory between simultaneously running programs."],
        "falseAnswers": ["The inclusion of binary code for which you don't have the source code in an executable.", "Discovery of global variables with the same name defined in two different source files.", "Changing one source file without having to recompile all source files."]
        }]

    template.generate(data, questions)
