import random

def generate(data):
	output = [] # will use this to construct the output that will be compared with the verilog output

	#0
	output.append("opcode = 20 funct = 20 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1") #except
	output.append("opcode = 00 funct = 20 zero = 0 alu_op = 010 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #add
	output.append("opcode = 08 funct = 20 zero = 0 alu_op = 010 rd_src = 1 alu_src2 = 01 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #addi
	output.append("opcode = 00 funct = 22 zero = 0 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") 
	output.append("opcode = 22 funct = 22 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1") 
	#5
	output.append("opcode = 00 funct = 24 zero = 0 alu_op = 100 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #5
	output.append("opcode = 0c funct = 24 zero = 0 alu_op = 100 rd_src = 1 alu_src2 = 10 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
	output.append("opcode = 00 funct = 25 zero = 0 alu_op = 101 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
	output.append("opcode = 0d funct = 25 zero = 0 alu_op = 101 rd_src = 1 alu_src2 = 10 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
	output.append("opcode = 25 funct = 25 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1") 
	#10
	output.append("opcode = 00 funct = 27 zero = 0 alu_op = 110 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #10
	output.append("opcode = 27 funct = 27 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1")
	output.append("opcode = 00 funct = 26 zero = 0 alu_op = 111 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0")
	output.append("opcode = 26 funct = 26 zero = 0 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 1")
	output.append("opcode = 0e funct = 26 zero = 0 alu_op = 111 rd_src = 1 alu_src2 = 10 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") 
	## LAB 5 INSTRUCTIONS
	# 15
	output.append("opcode = 05 funct = 26 zero = 1 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #bne not taken
	output.append("opcode = 05 funct = 26 zero = 0 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 01 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #bne taken
	output.append("opcode = 04 funct = 26 zero = 0 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #beq not taken
	output.append("opcode = 04 funct = 26 zero = 1 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 01 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #beq taken
	output.append("opcode = 02 funct = 26 zero = 1 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 10 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #j
	# 20
	output.append("opcode = 00 funct = 08 zero = 1 alu_op = 000 rd_src = 0 alu_src2 = 00 control_type = 11 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #jr
	output.append("opcode = 0f funct = 08 zero = 1 alu_op = 000 rd_src = 1 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 1 writeenable = 1 except = 0") #lui
	output.append("opcode = 00 funct = 2a zero = 1 alu_op = 011 rd_src = 0 alu_src2 = 00 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 0 slt = 1 lui = 0 writeenable = 1 except = 0") #slt
	output.append("opcode = 23 funct = 2a zero = 1 alu_op = 010 rd_src = 1 alu_src2 = 01 control_type = 00 mem_read = 1 byte_load = 0 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #lw
	output.append("opcode = 24 funct = 2a zero = 1 alu_op = 010 rd_src = 1 alu_src2 = 01 control_type = 00 mem_read = 1 byte_load = 1 word_we = 0 byte_we = 0 slt = 0 lui = 0 writeenable = 1 except = 0") #lbu
	# 25
	output.append("opcode = 2b funct = 2a zero = 1 alu_op = 010 rd_src = 0 alu_src2 = 01 control_type = 00 mem_read = 0 byte_load = 0 word_we = 1 byte_we = 0 slt = 0 lui = 0 writeenable = 0 except = 0") #sw
	output.append("opcode = 28 funct = 2a zero = 1 alu_op = 010 rd_src = 0 alu_src2 = 01 control_type = 00 mem_read = 0 byte_load = 0 word_we = 0 byte_we = 1 slt = 0 lui = 0 writeenable = 0 except = 0") #sb

	data["correct_answers"]["output"] = output
	data["correct_answers"]["num_chars_input"] = 23
	data["correct_answers"]["filename"] = 'decoder'

	return data