import random
import string

OPCODES = [
{"op": "add",  "type": "r", "alu_op": "010", "opcode": 0, "func": 0x20, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
#{"op": "sub",  "type": "r", "alu_op": "011", "opcode": 0, "func": 0x22, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
#{"op": "and",  "type": "r", "alu_op": "100", "opcode": 0, "func": 0x24, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "or",   "type": "r", "alu_op": "101", "opcode": 0, "func": 0x25, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
#{"op": "nor",  "type": "r", "alu_op": "110", "opcode": 0, "func": 0x27, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
#{"op": "xor",  "type": "r", "alu_op": "111", "opcode": 0, "func": 0x26, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "addi", "type": "i", "alu_op": "010", "opcode": 0x8, "rd_src": '1', "wr_enable": '1', "alu_src2": '01', "control_type": "00", "lui": "0", "slt": "0"},
#{"op": "andi", "type": "i", "alu_op": "100", "opcode": 0xc, "rd_src": '1', "wr_enable": '1', "alu_src2": '10', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "ori",  "type": "i", "alu_op": "101", "opcode": 0xd, "rd_src": '1', "wr_enable": '1', "alu_src2": '10', "control_type": "00", "lui": "0", "slt": "0"},
#{"op": "xori", "type": "i", "alu_op": "111", "opcode": 0xe, "rd_src": '1', "wr_enable": '1', "alu_src2": '10', "control_type": "00", "lui": "0", "slt": "0"},
{"op": 'j', 'type': 'j', "alu_op": "xxx", "opcode": 0x2, "rd_src": 'x', "wr_enable": '0', "alu_src2": 'xx', "control_type": "10", "lui": "x", "slt": "x"},
{"op": 'jr', 'type': 'r', "alu_op": "xxx", "opcode": 0, "func": 0x8, "rd_src": 'x', "wr_enable": '0', "alu_src2": 'xx', "control_type": "11", "lui": "x", "slt": "x"},
{"op": 'beq', 'type': 'i', "alu_op": "011", "opcode": 0x4, "rd_src": 'x', "wr_enable": '0', "alu_src2": '00', "control_type": "01", "lui": "x", "slt": "x"},
{"op": 'bne', 'type': 'i', "alu_op": "011", "opcode": 0x5, "rd_src": 'x', "wr_enable": '0', "alu_src2": '00', "control_type": "01", "lui": "x", "slt": "x"},
{"op": 'lui', 'type': 'i', "alu_op": "xxx", "opcode": 0xf, "rd_src": '1', "wr_enable": '1', "alu_src2": 'xx', "control_type": "00", "lui": "1", "slt": "x"},
{"op": 'slt', 'type': 'r', "alu_op": "011", "opcode": 0, "func": '0x2a', "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "1"},
{"op": 'slti', 'type': 'i', "alu_op": "011", "opcode": 0xa, "rd_src": '1', "wr_enable": '1', "alu_src2": '01', "control_type": "00", "lui": "0", "slt": "1"},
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