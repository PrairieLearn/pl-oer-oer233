import random
import string

OPCODES = [
{"op": 'blez', 'type': 'i', "alu_op": "010", "opcode": 0x6, "rd_src": 'x', "wr_enable": '0', "alu_src2": '11', "control_type": "xx", "lui": "x", "slt": "x", "byte_we": "0", "word_we": "0", "mem_read": "x", "byte_load": "x"},
]

def generate(data):
  idx = random.randint(0,len(OPCODES) - 1)

  rs = random.randint(0,31)
  rt = random.randint(0,31)
  rd = random.randint(1,31)
  imm = random.randint(-2**15,2**15)
  addr = random.randint(0, 2**25)

  if OPCODES[idx]["type"] == 'r':
    if OPCODES[idx]["op"] == 'jr':
      inst_str = OPCODES[idx]["op"] + ' $' + str(rs)
    else:
      inst_str = OPCODES[idx]["op"] + ' $' + str(rd) + ', $' + str(rs) + ', $' + str(rt)
  elif OPCODES[idx]["type"] == 'i':
    if OPCODES[idx]["op"] == 'lui':
      inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', ' + str(imm)
    else:
      inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', $' + str(rs) + ', ' + str(imm)
  elif OPCODES[idx]["type"] == 'j':
    inst_str = OPCODES[idx]["op"] + ' ' + hex(addr)
    data["correct_answers"]["rdest"] = "{0:05b}".format(rt)

  data["params"]["inst"] = inst_str

  for key in OPCODES[idx]:
    data["correct_answers"][key] = OPCODES[idx][key]

  return data

def grade(data):
  allowed_alu_ops = ['010', '011', '101', '111']
  score = 0

  if data["submitted_answers"]["alu_op"] in allowed_alu_ops:
    score += 0.15
    data["partial_scores"]["alu_op"]["score"] = 1
  else:
    data["partial_scores"]["alu_op"]["score"] = 0

  if data["submitted_answers"]["rd_src"] == data["correct_answers"]["rd_src"]:
    score += 0.15
    data["partial_scores"]["rd_src"]["score"] = 1
  else:
    data["partial_scores"]["rd_src"]["score"] = 0

  if data["submitted_answers"]["wr_enable"] == data["correct_answers"]["wr_enable"]:
    score += 0.15
    data["partial_scores"]["wr_enable"]["score"] = 1
  else:
    data["partial_scores"]["wr_enable"]["score"] = 0

  if data["submitted_answers"]["alu_src2"] == data["correct_answers"]["alu_src2"]:
    score += 0.15
    data["partial_scores"]["alu_src2"]["score"] = 1
  else:
    data["partial_scores"]["alu_src2"]["score"] = 0

  errors = 0
  for key in data["submitted_answers"]:
    if key[0] == 'b':
      data["partial_scores"][key]["score"] = None
      if data["submitted_answers"][key] != data["correct_answers"][key]:
        errors += 1

  if errors == 0:
    score += 0.4
    data["feedback"]["truth-table"] = "All rows of the truth table are correct"
  elif errors == 1:
    score += 0.2
    data["feedback"]["truth-table"] = "One row of your truth table is wrong"
  else:
    data["feedback"]["truth-table"] = "More than one row of your truth table is wrong"

  data["score"] = score
