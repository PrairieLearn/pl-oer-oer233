import loop_dep_template.server as template

def generate(data):

    questions = [
	    ["for (int i = 1 ; i < N-1 ; i ++) {\n    A[i] = A[i+1] + c*(x[i-1] - x[i+1]);\n}", "WAR", "WAR dependence on A"],
	    ["for (int i = 1 ; i < N-1 ; i ++) {\n    A[i+1] = A[i-1] + c*(x[i-1] - x[i+1]);\n}", "RAW", "RAW dependence on A"],
	    ["for (int i = 1 ; i < N-2 ; i += 2) {\n    A[i+2] = A[i] * B[i-1] + C[i];\n}", "RAW", "RAW dependence on A"],
	    ["for (int i = 1 ; i < N-2 ; i ++) {\n    A[i+2] = A[i] * B[i-1] + C[i];\n}", "RAW", "RAW dependence on A"],
	    ["for (int i = 1 ; i < N-2 ; i ++) {\n    A[i+2] = A[i] * B[i-1] + C[i];\n}", "RAW", "RAW dependence on A"],
	    ["for (int i = 1 ; i < N-1 ; i ++) {\n    A[i] = A[i+2] * B[i-1] + C[i-1];\n}", "WAR", "WAR dependence on A"],
	    ["for (int i = 1 ; i < N ; i ++) {\n    A[i-1] = A[i] * B[i] + C[i];\n}", "WAR", "WAR dependence on A"]
                ]

    # Renders the template using data from info.json["options"]["questions"]
    # Stores rendered html in data["params"]["question"]
    template.generate(data, questions)

