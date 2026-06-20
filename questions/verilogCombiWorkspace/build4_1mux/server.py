import random
def generate(data):
    # Read desired output from mux.txt
    rows = []
    table = open(f'specs/mux.txt', 'r')
    for line in table:  
        rows.append(line[:-1].strip())

    # desired output sequence must go in data["correct_answers"]["output"]
    # should look something like
    # inputs = 0 0  outputs = 0   
    # inputs = 0 1  outputs = 1   
    # will look different depending on the number of inputs, look at verilog output to verify exact format
    # there will be two spaces after each "inputs = xxxx"
    # there will be three space after each "outputs = x"
    data["correct_answers"]["output"] = rows

    # num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
    data["correct_answers"]["num_chars_input"] = 20
    data["correct_answers"]["filename"] = "mux"

    return data