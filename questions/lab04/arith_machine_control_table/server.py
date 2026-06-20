def generate(data):
  # add -- done
  data["correct_answers"]["add_op"] = "000000"
  data["correct_answers"]["add_func"] = "100000"
  data["correct_answers"]["add_alu_op"] = "010"
  data["correct_answers"]["add_rd_src"] = "0"
  data["correct_answers"]["add_alu_src2"] = "00"
  data["correct_answers"]["add_wr_enable"] = "1"

  # sub -- done
  data["correct_answers"]["sub_op"] = "000000"
  data["correct_answers"]["sub_func"] = "100010"
  data["correct_answers"]["sub_alu_op"] = "011"
  data["correct_answers"]["sub_rd_src"] = "0"
  data["correct_answers"]["sub_alu_src2"] = "00"
  data["correct_answers"]["sub_wr_enable"] = "1"

  # and -- done
  data["correct_answers"]["and_op"] = "000000"
  data["correct_answers"]["and_func"] = "100100"
  data["correct_answers"]["and_alu_op"] = "100"
  data["correct_answers"]["and_rd_src"] = "0"
  data["correct_answers"]["and_alu_src2"] = "00"
  data["correct_answers"]["and_wr_enable"] = "1"
  
  # or -- done
  data["correct_answers"]["or_op"] = "000000"
  data["correct_answers"]["or_func"] = "100101"
  data["correct_answers"]["or_alu_op"] = "101"
  data["correct_answers"]["or_rd_src"] = "0"
  data["correct_answers"]["or_alu_src2"] = "00"
  data["correct_answers"]["or_wr_enable"] = "1"

  # nor -- done
  data["correct_answers"]["nor_op"] = "000000"
  data["correct_answers"]["nor_func"] = "100111"
  data["correct_answers"]["nor_alu_op"] = "110"
  data["correct_answers"]["nor_rd_src"] = "0"
  data["correct_answers"]["nor_alu_src2"] = "00"
  data["correct_answers"]["nor_wr_enable"] = "1"

  # xor -- done
  data["correct_answers"]["xor_op"] = "000000"
  data["correct_answers"]["xor_func"] = "100110"
  data["correct_answers"]["xor_alu_op"] = "111"
  data["correct_answers"]["xor_rd_src"] = "0"
  data["correct_answers"]["xor_alu_src2"] = "00"
  data["correct_answers"]["xor_wr_enable"] = "1"

  # addi -- done, check over
  data["correct_answers"]["addi_op"] = "001000"
  data["correct_answers"]["addi_func"] = "xxxxxx"
  data["correct_answers"]["addi_alu_op"] = "010"
  data["correct_answers"]["addi_rd_src"] = "1"
  data["correct_answers"]["addi_alu_src2"] = "01"
  data["correct_answers"]["addi_wr_enable"] = "1"

  # andi 
  data["correct_answers"]["andi_op"] = "001100"
  data["correct_answers"]["andi_func"] = "xxxxxx"
  data["correct_answers"]["andi_alu_op"] = "100"
  data["correct_answers"]["andi_rd_src"] = "1"
  data["correct_answers"]["andi_alu_src2"] = "10"
  data["correct_answers"]["andi_wr_enable"] = "1"

  # ori
  data["correct_answers"]["ori_op"] = "001101"
  data["correct_answers"]["ori_func"] = "xxxxxx"
  data["correct_answers"]["ori_alu_op"] = "101"
  data["correct_answers"]["ori_rd_src"] = "1"
  data["correct_answers"]["ori_alu_src2"] = "10"
  data["correct_answers"]["ori_wr_enable"] = "1"

  # xori
  data["correct_answers"]["xori_op"] = "001110"
  data["correct_answers"]["xori_func"] = "xxxxxx"
  data["correct_answers"]["xori_alu_op"] = "111"
  data["correct_answers"]["xori_rd_src"] = "1"
  data["correct_answers"]["xori_alu_src2"] = "10"
  data["correct_answers"]["xori_wr_enable"] = "1"

  return data
