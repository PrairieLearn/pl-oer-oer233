import loop_dep_template.server as template

def generate(data):

    questions = [
	    ["for (int i = 1 ; i < (N-1) ; i += 2) {\n    A[i] = C[i+1] - D[i-1];\n    A[i+1] = D[i+1] - C[i-1];\n}", "NODEP", "No cross iteration dependences.  The readers and writers are distinct."],
	    ["for (int i = 1 ; i < (N-1) ; i += 2) {\n    A[i] = C[i] - D[i+1];\n    A[i+1] = D[i+1] - C[i];\n}", "NODEP", "No cross iteration dependences.  The readers and writers are distinct."],
	    ["for (int i = 0 ; i < N ; i ++) {\n    A[i] = C[i] - D[i];\n    B[i] = C[i] * D[i];\n}", "NODEP", "No cross iteration dependences.  The readers and writers are distinct."]
                ]

    # Renders the template using data from info.json["options"]["questions"]
    # Stores rendered html in data["params"]["question"]
    template.generate(data, questions)

