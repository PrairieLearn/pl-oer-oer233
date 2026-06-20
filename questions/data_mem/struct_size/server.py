import random

def generate(data):

    primitives = [{"freq": 5, "name": "char", "size": 1}, 
                         {"freq": 3, "name": "unsigned char", "size": 1}, 
    		         {"freq": 1, "name": "short", "size": 2}, 
    		         {"freq": 1, "name": "unsigned short", "size": 2}, 
    		         {"freq": 4, "name": "int", "size": 4}, 
    		         {"freq": 2, "name": "unsigned", "size": 4}, 
    		         {"freq": 2, "name": "unsigned int", "size": 4}, 
    		         {"freq": 1, "name": "unsigned long long", "size": 8}, 
    		         {"freq": 2, "name": "long long", "size": 8}, 
    		         {"freq": 1, "name": "long long int", "size": 8}, 
    		         {"freq": 1, "name": "float", "size": 4}, 
    		         {"freq": 1, "name": "double", "size": 8}]
    def primitive(primType, varName, length):
        del length
        return {
            "text": primType["name"] + " " + varName,
            "alignment": primType["size"],
            "size": primType["size"]
        }
    def pointer(primType, varName, length):
        del length
        return {
            "text": primType["name"] + " *" + varName,
            "alignment": 4,
            "size": 4
        }
    def doublePointer(primType, varName, length):
        del length
        return {
            "text": primType["name"] + " **" + varName,
            "alignment": 4,
            "size": 4
        }
    def array(primType, varName, length):
        return {
            "text": primType["name"] + " " + varName + "[" + str(length) + "]",
            "alignment": primType["size"],
            "size": primType["size"] * length
        }
    def pointerArray(primType, varName, length):
        return {
            "text": primType["name"] + " *" + varName + "[" + str(length) + "]",
            "alignment": 4,
            "size": 4 * length
        }

    templates = [
        {"freq": 10.0, "func": primitive}, 
    	{"freq": 4.0, "func": pointer}, 
    	{"freq": 1.0, "func": doublePointer}, 
    	{"freq": 4.0, "func": array}, 
    	{"freq": 2.0, "func": pointerArray}
    ]

    def computePadding(size, alignment):
        return (80000 + alignment - size) % alignment

    number = random.randint(4, 5)
    size = 0
    largestAlignment = 0
    solution = ""
    structure = ""
    names = ["a", "b", "c", "d", "e", "f", "g", "h"]
    
    for i in range(number):
        template = random.choices(templates, weights=[t["freq"] for t in templates])[0]["func"]
        primitive = random.choices(primitives, weights=[p["freq"] for p in primitives])[0]
        result = template(primitive, names[i], random.randint(4, 20))
        structure += "  " + result["text"] + ";\n"
        padding = computePadding(size, result["alignment"])
        if padding != 0:
            solution += str(padding) + " bytes of padding\n"
        size += padding + result["size"]
        solution += str(result["size"]) + " bytes : " + result["text"] + "\n"
        largestAlignment = max(largestAlignment, result["alignment"])
    
    padding = computePadding(size, largestAlignment)
    size += padding
    solution += str(padding) + " bytes of padding to make it a multiple of " + str(largestAlignment) + "\n"
    structure = structure[0:-1]
    params = {"structure" : structure, "solution": solution, "size": size}
    data["correct_answers"]["size"] = size
    data["params"] = params
    return data