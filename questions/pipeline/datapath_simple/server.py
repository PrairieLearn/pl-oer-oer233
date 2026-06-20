import random
import string

OPCODES = [
{"op": "add",  "type": "r", "alu_op": "010", "opcode": 0, "func": 0x20, "rd_src": '1', "wr_enable": '1', "alu_src2": '0', "control_type": "0", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
#{"op": "sub",  "type": "r", "alu_op": "011", "opcode": 0, "func": 0x22, "rd_src": '1', "wr_enable": '1', "alu_src2": '0', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
#{"op": "and",  "type": "r", "alu_op": "100", "opcode": 0, "func": 0x24, "rd_src": '1', "wr_enable": '1', "alu_src2": '0', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
#{"op": "or",   "type": "r", "alu_op": "101", "opcode": 0, "func": 0x25, "rd_src": '1', "wr_enable": '1', "alu_src2": '0', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
{"op": "nor",  "type": "r", "alu_op": "110", "opcode": 0, "func": 0x27, "rd_src": '1', "wr_enable": '1', "alu_src2": '0', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
#{"op": "xor",  "type": "r", "alu_op": "111", "opcode": 0, "func": 0x26, "rd_src": '1', "wr_enable": '1', "alu_src2": '0', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
{"op": "addi", "type": "i", "alu_op": "010", "opcode": 0x8, "rd_src": '0', "wr_enable": '1', "alu_src2": '1', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
#{"op": "andi", "type": "i", "alu_op": "100", "opcode": 0xc, "rd_src": '0', "wr_enable": '1', "alu_src2": '1', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
{"op": "ori",  "type": "i", "alu_op": "101", "opcode": 0xd, "rd_src": '0', "wr_enable": '1', "alu_src2": '1', "control_type": "0", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
#{"op": "xori", "type": "i", "alu_op": "111", "opcode": 0xe, "rd_src": '0', "wr_enable": '1', "alu_src2": '1', "control_type": "00", "lui": "0", "slt": "0", "mem_to_reg": "0", "word_we": "0", "mem_read": "0", "byte_load": "x"},
{"op": 'beq', 'type': 'i', "alu_op": "011", "opcode": 0x4, "rd_src": 'x', "wr_enable": '0', "alu_src2": '0', "control_type": "1", "lui": "x", "slt": "x", "mem_to_reg": "x", "word_we": "0", "mem_read": "0", "byte_load": "x"},
{"op": 'lw', 'type': 'i', "alu_op": "010", "opcode": 0x23, "rd_src": '0', "wr_enable": '1', "alu_src2": '1', "control_type": "0", "lui": "0", "slt": "x", "mem_to_reg": "1", "word_we": "0", "mem_read": "1", "byte_load": "0"},
{"op": 'sw', 'type': 'i', "alu_op": "010", "opcode": 0x2b, "rd_src": 'x', "wr_enable": '0', "alu_src2": '1', "control_type": "0", "lui": "x", "slt": "x", "mem_to_reg": "x", "word_we": "1", "mem_read": "0", "byte_load": "x"},
]

MEM_INSTRUCTIONS = ['lbu', 'lhu', 'lh', 'lb', 'll', 'lw', 'sb', 'sc', 'sh', 'sw']

STAGE_SIGNALS = {'ID': ['rs', 'rt'], 'EX': ['alu_src2', 'alu_op', 'rd_src', 'control_type'], 'MEM': ['mem_read', 'word_we'], 'WB': ['mem_to_reg', 'rd', 'wr_enable']}

def generate(data):
  idx = random.randint(0,len(OPCODES) - 1)

  rs = random.randint(0,31)
  rt = random.randint(0,31)
  rd = random.randint(1,31)
  imm = random.randint(-2**4,2**4) // 4 * 4
  addr = random.randint(0, 2**25)

  if OPCODES[idx]["type"] == 'r':
    if OPCODES[idx]["op"] == 'jr':
      inst_str = OPCODES[idx]["op"] + ' $' + str(rs)
    else:
      inst_str = OPCODES[idx]["op"] + ' $' + str(rd) + ', $' + str(rs) + ', $' + str(rt)
  elif OPCODES[idx]["type"] == 'i':
    if OPCODES[idx]["op"] == 'lui':
      inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', ' + str(imm)
    elif OPCODES[idx]["op"] in MEM_INSTRUCTIONS:
      inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', ' + str(imm) + '($' + str(rs) + ')'
    elif OPCODES[idx]["op"] == 'beq':
      inst_str = OPCODES[idx]["op"] + ' $' + str(rs) + ', $' + str(rt) + ', ' + str(imm)
    else:
      inst_str = OPCODES[idx]["op"] + ' $' + str(rt) + ', $' + str(rs) + ', ' + str(imm)
  elif OPCODES[idx]["type"] == 'j':
    inst_str = OPCODES[idx]["op"] + ' ' + hex(addr)
    data["correct_answers"]["rdest"] = "{0:05b}".format(rt)

  if OPCODES[idx]["op"] == 'beq':
    data['params']['message'] = 'Assume the branch is taken' 

  data["params"]["inst"] = inst_str

  for key in OPCODES[idx]:
    data["correct_answers"][key] = ''
  data['correct_answers']['rs'] = ''
  data['correct_answers']['rt'] = ''
  data['correct_answers']['rd'] = ''

  stage = random.choice(list(STAGE_SIGNALS.keys()))
  data['params']['stage'] = stage

  if stage == 'ID':
    data["correct_answers"]['rs'] = f'{rs:05b}'
    data["correct_answers"]['rt'] = f'{rt:05b}'
  elif stage == 'EX' or stage == 'MEM':
    for key in STAGE_SIGNALS[stage]:
      data["correct_answers"][key] = OPCODES[idx][key]
  else:
    data["correct_answers"]['wr_enable'] = OPCODES[idx]['wr_enable']
    data["correct_answers"]['mem_to_reg'] = OPCODES[idx]['mem_to_reg']
    if OPCODES[idx]["type"] == 'r':
      data["correct_answers"]['rd'] = f'{rd:05b}'
    elif OPCODES[idx]["op"] in ['lw', 'addi', 'andi', 'ori', 'xori']:
      data["correct_answers"]['rd'] = f'{rt:05b}'
    else:
      data["correct_answers"]['rd'] = 'x'

  return data

def grade(data):
  score = 1
  for key in data['submitted_answers']:
    if data['correct_answers'][key] == 'x':
      if data['submitted_answers'][key] != '' or data['submitted_answers'][key] != None:
        data['partial_scores'][key]['score'] = 1
      else:
        score -= 0.25
    elif data['correct_answers'][key] != data['submitted_answers'][key]:
      score -= 0.25

  data['score'] = max(0.0, score)
