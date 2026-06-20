import random 
import os
import re

directory = "vcd_files" # directory of vcd files when running PL
# directory = r"questions\verilogSeq\adder\vcd_files" # directory of vcd files when running locally

file_names = os.listdir(directory)


def expand_weighted_filenames(filenames):
  options = []

  for filename in filenames:
      match = re.search(r"_WT(\d+)\.", filename)
      if match:
          weight = int(match.group(1))
          for _ in range(weight):
              options.append(filename)
      else:
          options.append(filename)

  options = [options.replace("adder_", "").replace(".vcd", "") for options in options]
  return options



def generate(data):
  OPTIONS = expand_weighted_filenames(file_names)
  option = random.choice(OPTIONS)
  option_html = option.split("_WT")[0]

  with open(f'explanations/adder_{option_html}.html', 'r') as file:
    data['params']['feedback'] = file.read()


  with open(f'vcd_files/adder_{option}.vcd', 'r') as file:
    vcd_file = file.read()

  data["params"]["_workspace_files"] = [
    {
      "name" : "adder.vcd", 
      "contents" : vcd_file
    }
  ]

  if option_html.split('_', 1)[0] == 'reset':
    data['params']['reset'] = 'correct="true"'
  else:
    data['params'][option_html] = 'correct="true"'

  return data