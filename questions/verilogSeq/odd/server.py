import random

def generate(data):

  output = [] # will use this to construct the output that will be compared with the verilog output

  output.append("i = 0  o = x ")
  output.append("i = 0  o = 0 ")
  output.append("i = 1  o = 0 ")
  output.append("i = 0  o = 1 ")
  output.append("i = 1  o = 1 ")
  output.append("i = 1  o = 0 ")
  output.append("i = 0  o = 1 ")
  output.append("i = 1  o = 1 ")
  output.append("i = 0  o = 0 ")

  # desired output sequence must go in data["correct_answers"]["output"]
  # should look something like
  # i = 0  o = 0
  # i = 1  o = 1
  data["correct_answers"]["output"] = output

  # num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
  data["correct_answers"]["num_chars_input"] = 7
  data["correct_answers"]["filename"] = "odd_counter"

  return data