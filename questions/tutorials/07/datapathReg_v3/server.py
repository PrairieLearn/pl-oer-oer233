import random
import string

OPCODES = [
{"op": "add",  "type": "r", "alu_op": "010", "opcode": 0, "func": 0x20, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
# {"op": "sub",  "type": "r", "alu_op": "011", "opcode": 0, "func": 0x22, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "and",  "type": "r", "alu_op": "100", "opcode": 0, "func": 0x24, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "or",   "type": "r", "alu_op": "101", "opcode": 0, "func": 0x25, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
# {"op": "nor",  "type": "r", "alu_op": "110", "opcode": 0, "func": 0x27, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "xor",  "type": "r", "alu_op": "111", "opcode": 0, "func": 0x26, "rd_src": '0', "wr_enable": '1', "alu_src2": '00', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "addi", "type": "i", "alu_op": "010", "opcode": 0x8, "rd_src": '1', "wr_enable": '1', "alu_src2": '01', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "andi", "type": "i", "alu_op": "100", "opcode": 0xc, "rd_src": '1', "wr_enable": '1', "alu_src2": '10', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "ori",  "type": "i", "alu_op": "101", "opcode": 0xd, "rd_src": '1', "wr_enable": '1', "alu_src2": '10', "control_type": "00", "lui": "0", "slt": "0"},
{"op": "xori", "type": "i", "alu_op": "111", "opcode": 0xe, "rd_src": '1', "wr_enable": '1', "alu_src2": '10', "control_type": "00", "lui": "0", "slt": "0"},
]

def generate(data):
  idx = random.randint(0,len(OPCODES) - 1)

  rs = random.randint(1,7)
  rt = random.randint(1,7)
  rd = random.randint(1,7)
  imm = random.randint(0,2**15) # (-2**15,2**15)

  # Generate random reg file
  rData = []
  rData.append(0)
  for ii in range(7):
    rData.append(random.randint(0,255))
    data["params"]["reg{}".format(ii+1)] = "0x{0:08x}".format(rData[ii+1])

  data["correct_answers"]["rs"] = "{0:05b}".format(rs)
  data["correct_answers"]["Rrs"] = "{0:08x}".format(rData[rs])
  data["correct_answers"]["rt"] = "{0:05b}".format(rt)
  data["correct_answers"]["Rrt"] = "{0:08x}".format(rData[rt])

  if OPCODES[idx]["type"] == 'r':
    data["correct_answers"]["rd"] = "{0:05b}".format(rd)
    alu_data2 = rData[rt]
    data["correct_answers"]["alu_data2"] = "{0:08x}".format(rData[rt])
  else:
    data["correct_answers"]["rt"] = "{0:05b}".format(rt)
    alu_data2 = imm
    data["correct_answers"]["alu_data2"] = "{0:08x}".format(alu_data2)

  if OPCODES[idx]["alu_op"] == '010':
    data["correct_answers"]["alu_out"] = "{0:08x}".format(rData[rs] + alu_data2)
  elif OPCODES[idx]["alu_op"] == '100':
    data["correct_answers"]["alu_out"] = "{0:08x}".format(rData[rs] & alu_data2)
  elif OPCODES[idx]["alu_op"] == '101':
    data["correct_answers"]["alu_out"] = "{0:08x}".format(rData[rs] | alu_data2)
  elif OPCODES[idx]["alu_op"] == '111':
    data["correct_answers"]["alu_out"] = "{0:08x}".format(rData[rs] ^ alu_data2)

  ### Code for formatting instructions for display

  if OPCODES[idx]["type"] == 'r':
    if OPCODES[idx]["op"] == 'jr':
      inst_str = OPCODES[idx]["op"] + ' $' + str(rs)
    else:
      inst_str = OPCODES[idx]["op"] + ' $' + str(rd) + ', $' + str(rs) + ', $' + str(rt)
  elif OPCODES[idx]["type"] == 'i':
    if OPCODES[idx]["op"] == 'lui':
      inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', ' + str(imm)
    else:
      inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', $' + str(rs) + ', ' + '0x{0:04x}'.format(imm)
  elif OPCODES[idx]["type"] == 'j':
    inst_str = OPCODES[idx]["op"] + ' ' + hex(addr)

  data["params"]["inst"] = inst_str

  return data