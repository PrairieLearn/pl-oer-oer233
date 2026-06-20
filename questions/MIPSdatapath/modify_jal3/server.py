import random
import string

OPCODES = [
{"op": 'jal', 'type': 'j', "alu_op": "xxx", "opcode": 0x3, "rd_src": 'x', "wr_enable": '1', "alu_src2": 'xx', "control_type": "10", "lui": "x", "slt": "x", "byte_we": "0", "word_we": "0", "mem_read": "x", "byte_load": "x"},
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