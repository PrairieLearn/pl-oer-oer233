import loop_dep_template.server as template

def generate(data):

    questions = [
	    ["for (int i = 1 ; i < N - 3 ; i ++) {\n    A[i] = B[i-1] / C[i];\n    B[i] = D[i+3] * (A[i] + E[i]);\n}", "RAW", "The only cross-iteration dependence is a RAW from B[i] to B[i-1]."],
	    ["for (int i = 0 ; i < N - 3 ; i ++) {\n    A[i] = B[i] / C[i];\n    D[i] = D[i+3] * (A[i] + E[i]);\n}", "WAR", "The only cross-iteration dependence is a WAR from D[i+3] to D[i]."],
	    ["for (int i = 0 ; i < N - 3 ; i ++) {\n    A[i] = B[i] / C[i];\n    C[i] = D[i+3] * (A[i] + E[i]);\n}", "NODEP", "No cross-iteration dependences."],
	    ["for (int i = 0 ; i < N - 3 ; i ++) {\n    A[i] = B[i] / C[i];\n    B[i+1] = D[i+3] * (A[i] + E[i]);\n}", "RAW", "The only cross-iteration dependence is a RAW from B[i+1] to B[i]."],
	    ["for (int i = 0 ; i < N - 3 ; i ++) {\n    A[i] = B[i] / C[i];\n    E[i] = D[i+3] * (A[i+1] + E[i]);\n}", "WAR", "The only cross-iteration dependence is a WAR from A[i+1] to A[i]."]
                ]

    # Renders the template using data from info.json["options"]["questions"]
    # Stores rendered html in data["params"]["question"]
    template.generate(data, questions)

