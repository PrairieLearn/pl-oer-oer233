import random

def generate(data):

  output = [] # will use this to construct the output that will be compared with the verilog output

  output.append("clk = 0 en = 0 rst = 1 d = 0 q = 0 ")
  output.append("clk = 1 en = 0 rst = 0 d = 0 q = 0 ")
  output.append("clk = 0 en = 0 rst = 0 d = 5 q = 0 ")
  output.append("clk = 1 en = 0 rst = 0 d = 5 q = 0 ")
  output.append("clk = 0 en = 1 rst = 0 d = 5 q = 0 ")
  output.append("clk = 1 en = 1 rst = 0 d = 5 q = 5 ")
  output.append("clk = 0 en = 1 rst = 0 d = 8 q = 5 ")
  output.append("clk = 1 en = 1 rst = 0 d = 8 q = 8 ")
  output.append("clk = 0 en = 0 rst = 0 d = 8 q = 8 ")
  output.append("clk = 1 en = 0 rst = 0 d = 8 q = 8 ")
  output.append("clk = 0 en = 0 rst = 0 d = 3 q = 8 ")
  output.append("clk = 1 en = 0 rst = 0 d = 3 q = 8 ")
  output.append("clk = 0 en = 1 rst = 0 d = 3 q = 8 ")
  output.append("clk = 1 en = 1 rst = 0 d = 3 q = 3 ")
  output.append("clk = 0 en = 1 rst = 1 d = 3 q = 0 ")

  # desired output sequence must go in data["correct_answers"]["output"]
  # should look something like
  # i = 0  o = 0
  # i = 1  o = 1
  data["correct_answers"]["output"] = output

  # num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
#  data["correct_answers"]["num_chars_input"] = 0
  data["correct_answers"]["num_chars_input"] = 29
  data["correct_answers"]["filename"] = "reg"

  return data