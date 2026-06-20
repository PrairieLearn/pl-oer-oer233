import random
from itertools import product
import re

def generate(data):

    # Randomly choose between list of logical and biteise operators
    # TODO: troubleshoot .replace("&amp,", "&")
    OPS = ["&", "|", "^", "&&", "||"]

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

    S0 = random.randint(0, 1)
    S1 = S0 + 3
    data["params"]["operation0"] = (OPS[S0])
    data["params"]["operation1"] = (OPS[S1])

   # bitwise good, testing logical
    if OPS[S0] == "|":
        out0 = "0x{:02x}".format(A | B)
    elif OPS[S0] == "&":
        out0 = "0x{:02x}".format((A & B))
    elif OPS[S0] == "^":
        out0 = "0x{:02x}".format((A ^ B))
    elif OPS[S0] == "&&":
        if A and B:
            out0 = "0x{:02x}".format(1)
        else:
            out0 = "0x{:02x}".format(0)
    elif OPS[S0] == "||":
        if A or B:
            out0 = "0x{:02x}".format(1)
        else:
            out0 = "0x{:02x}".format(0)

    # populate data with the correct answer for each op
    out0 = bin( int(out0,16) )[2:]
    out0 = '0' * (8 - len(out0)) + out0
    data["correct_answers"]["out0"] = out0

   # bitwise good, testing logical
    if OPS[S1] == "|":
        out1 = "0x{:02x}".format(A | B)
    elif OPS[S1] == "&":
        out1 = "0x{:02x}".format((A & B))
    elif OPS[S1] == "^":
        out1 = "0x{:02x}".format((A ^ B))
    elif OPS[S1] == "&&":
        if A and B:
            out1 = "0x{:02x}".format(1)
        else:
            out1 = "0x{:02x}".format(0)
    elif OPS[S1] == "||":
        if A or B:
            out1 = "0x{:02x}".format(1)
        else:
            out1 = "0x{:02x}".format(0)

    # populate data with the correct answer for each op
    out1 = bin( int(out1,16) )[2:]
    out1 = '0' * (8 - len(out1)) + out1

    data["correct_answers"]["out1"] = out1

    return data
