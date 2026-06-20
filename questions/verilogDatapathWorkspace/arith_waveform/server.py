import random 
import os
import re

def generate(data):
  options = []

  directory = "vcd_files" # directory of vcd files when running PL
  # directory = r"questions\verilogSeq\adder\vcd_files" # directory of vcd files when running locally

  file_names = os.listdir(directory)
  for filename in file_names:
    options.append(filename)

  option = random.choice(options)
  option_html = option.replace(".vcd",".html")

  options = [options.replace("arith_machine", "").replace(".vcd", "") for options in options]

  with open(f'explanations/{option_html}', 'r') as file:
    data['params']['feedback'] = file.read()


  with open(f'vcd_files/{option}', 'r') as file:
    vcd_file = file.read()

  data["params"]["_workspace_files"] = [
    {
      "name" : "arith_machine.vcd", 
      "contents" : vcd_file
    }
  ]

  answer = option.replace(".vcd","").split('_')[2]
  data['params'][answer] = 'correct="true"'

  return data