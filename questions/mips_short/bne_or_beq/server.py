import random
import string
import math
import numpy as np
def generate(data):
  mips = ["         *** $t0, $0, branch\n         add $t0, $t0, 1\nbranch:  other operations"]
  codes = ["if (x == 0) {\n  x = x + 1;\n}", "if (x != 0) {\n  x = x + 1;\n}"]
  index = random.randint(0, len(codes)-1)

  correct_1 = ["bne", "beq"]





  data["params"]['mips'] = mips[0]
  data["params"]["code"] = codes[index]
  data["correct_answers"]["ans"] = str(correct_1[index])

  return data
