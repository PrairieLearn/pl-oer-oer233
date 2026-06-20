import loop_dep_template.server as template

def generate(data):

    questions = [
	    ["for (int i = 1 ; i < N ; i ++) {\n    temp = B[i] * C[i];\n    if (D[i] > temp) {\n        A[i-1] = temp;\n    } else {\n        A[i] = temp;\n    }\n}", "WAW", "Both iterations j and j+1 could write A[j], so there is a WAW dependence between the writes to A[i] and A[i-1]."],
	    ["for (int i = 1 ; i < N ; i ++) {\n    temp = B[i] * C[i];\n    if (D[i] > temp) {\n        A[i-1] = temp;\n    } else {\n        B[i] = temp;\n    }\n}", "NODEP", "No cross iteration dependence, only the WAR dependence within the iteration."],
	    ["for (int i = 1 ; i < N ; i ++) {\n    temp = B[i] * C[i];\n    if (D[i] > temp) {\n        B[i-1] = temp;\n    } else {\n        A[i] = temp;\n    }\n}", "WAR", "WAR dependence from B[i] to B[i-1]."],
	    ["for (int i = 0 ; i < N - 1 ; i ++) {\n    temp = B[i] * C[i];\n    if (D[i] > temp) {\n        B[i+1] = temp;\n    } else {\n        A[i] = temp;\n    }\n}", "RAW", "RAW dependence from B[i+1] to B[i]."]
                ]

    # Renders the template using data from info.json["options"]["questions"]
    # Stores rendered html in data["params"]["question"]
    template.generate(data, questions)

