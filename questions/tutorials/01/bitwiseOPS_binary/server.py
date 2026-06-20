import random
from itertools import product
import re

def generate(data):

    # Randomly choose between list of logical and biteise operators
    # TODO: troubleshoot .replace("&amp,", "&")
    OPS = ["|", "&", "^", "&&", "||"]

    # Generate random data
    A = random.randint(0, 127)
    B = random.randint(0, 127)
    # populate params with A and B, properly formatted to 2-digit hex
    data["params"]["A"] = "0x{:02x}".format(A)
    data["params"]["B"] = "0x{:02x}".format(B)

    Abinary = bin(A)[2:]
    Bbinary = bin(B)[2:]
    Abinary = '0' * (8 - len(Abinary)) + Abinary
    Bbinary = '0' * (8 - len(Bbinary)) + Bbinary
    data["params"]["Abinary"] = '0b' + Abinary
    data["params"]["Bbinary"] = '0b' + Bbinary

    S = random.randint(0, len(OPS) - 1)
    data["params"]["operation"] = (OPS[S])
   
   # bitwise good, testing logical 
    if OPS[S] == "|":
        out = "0x{:02x}".format(A | B)
    elif OPS[S] == "&":
        out = "0x{:02x}".format((A & B))
    elif OPS[S] == "^":
        out = "0x{:02x}".format((A ^ B))
    elif OPS[S] == "&&":
        if A and B:
            out = "0x{:02x}".format(1)
        else:
            out = "0x{:02x}".format(0)
    elif OPS[S] == "||":
        if A or B:
            out = "0x{:02x}".format(1)
        else:
            out = "0x{:02x}".format(0)
        
    # populate data with the correct answer for each op
    data["correct_answers"]["out"] = out

    out0 = bin( int(out,16) )[2:]
    out0 = '0' * (8 - len(out0)) + out0
    data["correct_answers"]["out0"] = out0

    return data
