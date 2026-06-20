import random
import string

OPCODES = [
{"op": "add",  "type": "r", "alu_op": "010", "opcode": 0, "func": 0x20, "rd_src": '0', "wr_enable": '1', "alu_src2": '00'},
{"op": "sub",  "type": "r", "alu_op": "011", "opcode": 0, "func": 0x22, "rd_src": '0', "wr_enable": '1', "alu_src2": '00'},
{"op": "and",  "type": "r", "alu_op": "100", "opcode": 0, "func": 0x24, "rd_src": '0', "wr_enable": '1', "alu_src2": '00'},
{"op": "or",   "type": "r", "alu_op": "101", "opcode": 0, "func": 0x25, "rd_src": '0', "wr_enable": '1', "alu_src2": '00'},
{"op": "nor",  "type": "r", "alu_op": "110", "opcode": 0, "func": 0x27, "rd_src": '0', "wr_enable": '1', "alu_src2": '00'},
{"op": "xor",  "type": "r", "alu_op": "111", "opcode": 0, "func": 0x26, "rd_src": '0', "wr_enable": '1', "alu_src2": '00'},
{"op": "addi", "type": "i", "alu_op": "010", "opcode": 0x8, "rd_src": '1', "wr_enable": '1', "alu_src2": '01'},
{"op": "andi", "type": "i", "alu_op": "100", "opcode": 0xc, "rd_src": '1', "wr_enable": '1', "alu_src2": '10'},
{"op": "ori",  "type": "i", "alu_op": "101", "opcode": 0xd, "rd_src": '1', "wr_enable": '1', "alu_src2": '10'},
{"op": "xori", "type": "i", "alu_op": "111", "opcode": 0xe, "rd_src": '1', "wr_enable": '1', "alu_src2": '10'},
]

CTRL_SIGNALS = {
"r": {"rd_src": 0, "wr_enable": 1, "alu_src2": 0}, 
"i": {"rd_src": 1, "wr_enable": 1, "alu_src2": 1},
}

def generate(data):
  idx = random.randint(0,len(OPCODES) - 1)

  rs = random.randint(0,31)
  rt = random.randint(0,31)
  rd = random.randint(0,31)
  imm = random.randint(-2**15,2**15)

  if OPCODES[idx]["type"] == 'r':
    inst_str = OPCODES[idx]["op"] + ' $' + str(rd) + ', $' + str(rs) + ', $' + str(rt)
    data["correct_answers"]["rdest"] = "{0:05b}".format(rd)
  else:
    inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', $' + str(rs) + ', ' + str(imm)
    data["correct_answers"]["rdest"] = "{0:05b}".format(rt)

  data["params"]["inst"] = inst_str
  data["correct_answers"]["rs"] = "{0:05b}".format(rs)
  data["correct_answers"]["rt"] = "{0:05b}".format(rt)

  data["correct_answers"]["rd_src"] = OPCODES[idx]["rd_src"]
  data["correct_answers"]["wr_enable"] = OPCODES[idx]["wr_enable"]
  data["correct_answers"]["alu_src2"] = OPCODES[idx]["alu_src2"]
  data["correct_answers"]["alu_op"] = OPCODES[idx]["alu_op"]

  return data