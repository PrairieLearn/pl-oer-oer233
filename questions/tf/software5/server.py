import true_false_template.server as template

def generate(data):

    questions = [
	    ["An abstraction layer is a way of hiding the implementation details of a thing that implements some functionality.", True, "Pretty much it's definition."], 
	    ["Instruction Set Architectures (ISAs) are sometimes described as an abstraction layer because they do not completely describe the behavior of each instruction.", False, "The word abstraction in CS relates to a separation of ideas from specific instances of those ideas, not in the elimination of important detail.  In the case of ISA's they are completely specified and not an 'abstract' interface in any way."],
	    ["Instruction Set Architectures (ISAs) serve as an abstraction layer because software written for a given instruction set will run on any processor that implements that instruction set.", True, "An abstraction layer separates interface (the instruction set) from the implementation (the specific processor organization)."],
	    ["Instruction Set Architectures (ISAs) are an abstraction layer because even though multiple different ISAs exist, they all implement the same kinds of operations (e.g., loads, adds, etc.).", False, "An abstraction layer describes a separation of interface (the ISA) from implementation (the processor design)."], 
	    ["The idea of an Instruction Set Architecture (ISA) enables binary compatibility.", True, "It does."], 
	    ["The idea of an Instruction Set Architecture (ISA) was invented after the first computer processors were built.", True, "Before the idea of ISAs, each new computer was developed with a new instruction set, so there wasn't any software compatibility between processors (without re-compilation)."],
	    ["The first Instruction Set Architecture (ISA) was developed in order to build the first computer.", False, "The idea of ISAs came long after computers were built.  Before the idea of ISAs, each new computer was developed with a new instruction set."]
	            ]

    #   Generates a true_false question using the questions in info.json
    #   Stores rendered template in data["params"]["question"]
    template.generate(data, questions)