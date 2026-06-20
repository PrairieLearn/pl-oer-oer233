import multiple_choice_template.server as template

def generate(data):

    questions = [
	    {
        "prompt": "In the C/C++ language, a variable declared outside of any function would be stored in which kind of memory?",  
	    "trueAnswers": ["the data segment"],
        "falseAnswers": ["the heap", "the stack", "the text segment", "other"]
        }, 
	    {
        "prompt": "In the C/C++ language, in which of the following places would the memory for the array 'A' be allocated?<pl-code language='C++'>void f() {\n   int A[8];\n   ...\n}</pl-code>",  
	    "trueAnswers": ["the stack"],
        "falseAnswers": ["the heap", "the data segment", "the text segment", "other"]
        }, 
	    {
        "prompt": "In the C/C++ language, in which of the following places would the <B>pointer</B> 'p' be allocated?<pl-code language='C++'>void f() {\n   int *p = new int[22];\n   ...\n}</pl-code>",  
	    "trueAnswers": ["the stack"],
        "falseAnswers": ["the heap", "the data segment", "the text segment", "other"]
        }, 
	    {
        "prompt": "In the C/C++ language, in which of the following places would the array that pointer 'p' points to be allocated?<pl-code language='C++'>void f() {\n   int *p = new int[22];\n   ...\n}</pl-code>",  
	    "trueAnswers": ["the heap"],
        "falseAnswers": ["the stack", "the data segment", "the text segment", "other"]  
        }]

    template.generate(data, questions)