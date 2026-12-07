import random

def generate(data):

  output = [] # will use this to construct the output that will be compared with the verilog output

  output.append("clk = 0 i = 0  o = x ") # 0
  output.append("clk = 1 i = 0  o = 0 ") # 1
  output.append("clk = 0 i = 0  o = 0 ") # 2
  output.append("clk = 1 i = 1  o = 0 ") # 3
  output.append("clk = 0 i = 1  o = 0 ") # 4
  output.append("clk = 1 i = 0  o = 1 ") # 5
  output.append("clk = 0 i = 0  o = 1 ") # 6
  output.append("clk = 1 i = 1  o = 1 ") # 7
  output.append("clk = 0 i = 1  o = 1 ") # 8
  output.append("clk = 1 i = 1  o = 0 ") # 9
  output.append("clk = 0 i = 1  o = 0 ") # 10
  output.append("clk = 1 i = 0  o = 1 ") # 11
  output.append("clk = 0 i = 0  o = 1 ") # 12
  output.append("clk = 1 i = 1  o = 1 ") # 13
  output.append("clk = 0 i = 1  o = 1 ") # 14
  output.append("clk = 1 i = 0  o = 0 ") # 15

  # desired output sequence must go in data["correct_answers"]["output"]
  # should look something like
  # i = 0  o = 0
  # i = 1  o = 1
  data["correct_answers"]["output"] = output

  # num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
  data["correct_answers"]["num_chars_input"] = 7
  data["correct_answers"]["filename"] = "odd_counter"

  return data