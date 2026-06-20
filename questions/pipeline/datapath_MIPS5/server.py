import string

def generate(data):

  # Instruction Decode
  data["correct_answers"]["id_ra1"] = "17"
  data["correct_answers"]["id_ra2"] = "18"
  # data["correct_answers"]["id_imm"] = 
  data["correct_answers"]["id_rd"] = "16"
  data["correct_answers"]["id_rt"] = "18"
  data["correct_answers"]["id_rd1"] = "117"
  data["correct_answers"]["id_rd2"] = "118"

  # Execute
  data["correct_answers"]["ex_alu_a"] = "110"
  data["correct_answers"]["ex_alu_b_0"] = "111"
  # data["correct_answers"]["ex_alu_b_1"] = 
  data["correct_answers"]["ex_rd"] = "9"
  data["correct_answers"]["ex_rt"] = "11"
  data["correct_answers"]["ex_rdst"] = "9"
  data["correct_answers"]["ex_alu_r"] = "110"

# Memory
  data["correct_answers"]["mem_a"] = "-1"
  data["correct_answers"]["mem_wd"] = "105"
  data["correct_answers"]["mem_rdst"] = "2"

# Write Back
  data["correct_answers"]["wb_mem_0"] = "132"
  data["correct_answers"]["wb_mem_1"] = "99"
  data["correct_answers"]["wb_mem_r"] = "99"
  data["correct_answers"]["wb_reg"] = "8"
  data["correct_answers"]["wb_wa"] = "8"
  data["correct_answers"]["wb_wd"] = "99"

# Control Signals
  data["correct_answers"]["regWrite"] = "1"
  data["correct_answers"]["aluSrc"] = "0"
  data["correct_answers"]["aluOP"] = "100"
  data["correct_answers"]["regDst"] = "1"
  data["correct_answers"]["memWrite"] = "0"
  data["correct_answers"]["memRead"] = "0"
  data["correct_answers"]["memToReg"] = "1"

  return data