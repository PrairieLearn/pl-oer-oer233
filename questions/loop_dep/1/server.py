import loop_dep_template.server as template

def generate(data):

    questions = [
	    ["for (int i = 1 ; i < N ; i ++) {\n    A[i] = A[i] + B[i] + C[i-1];\n}", "NODEP", "No cross-iteration dependence"],
	    ["for (int i = 1 ; i < N ; i ++) {\n    A[i] = A[i-1] + B[i] + C[i];\n}", "RAW", "RAW dependence on A"],
	    ["for (int i = 1 ; i < N-1 ; i ++) {\n    A[i] = A[i+1] + B[i] + C[i-1];\n}", "WAR", "WAR dependence on A"],
	    ["for (int i = 0 ; i < N ; i += 2) {\n    A[i] = A[i] * B[i+1];\n    A[i+1] = A[i+1] * B[i];\n}", "NODEP", "No dependences at all"]
                ]


    # Renders the template using data from info.json["options"]["questions"]
    # Stores rendered html in data["params"]["question"]
    template.generate(data, questions)

