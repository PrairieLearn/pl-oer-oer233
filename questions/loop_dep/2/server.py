import loop_dep_template.server as template

def generate(data):

    questions = [
	    ["for (int i = 0 ; i < N/2 ; i ++) {\n    A[i] = k*A[i] - B[i + N/2];\n}", "NODEP", "No cross iteration dependences."],
	    ["for (int i = 1 ; i < N/2 ; i ++) {\n    A[i] = A[i] * (B[i+1] - B[i-1]);\n}", "NODEP", "No cross iteration dependences."],
	    ["for (int i = 1 ; i < N-1 ; i ++) {\n    A[i] = A[i] + c*(x[i-1] - x[i+1]);\n}", "NODEP", "No cross iteration dependences."],
	    ["for (int i = 2 ; i < N-2; i += 2) {\n    A[i] = (A[i-1] + A[i] + A[i+1]) / 3;\n}", "NODEP", "No cross iteration dependences."]
                ]

    # Renders the template using data from info.json["options"]["questions"]
    # Stores rendered html in data["params"]["question"]
    template.generate(data, questions)

