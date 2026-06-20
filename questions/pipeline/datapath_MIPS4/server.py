import string

def generate(data):

  # Instruction Decode
  data["correct_answers"]["id_ra1"] = "10"
  data["correct_answers"]["id_ra2"] = "11"
  # data["correct_answers"]["id_imm"] = 
  data["correct_answers"]["id_rd"] = "9"
  data["correct_answers"]["id_rt"] = "11"
  data["correct_answers"]["id_rd1"] = "110"
  data["correct_answers"]["id_rd2"] = "111"

  # Execute
  data["correct_answers"]["ex_alu_a"] = "104"
  data["correct_answers"]["ex_alu_b_0"] = "105"
  # data["correct_answers"]["ex_alu_b_1"] = 
  data["correct_answers"]["ex_rd"] = "2"
  data["correct_answers"]["ex_rt"] = "5"
  data["correct_answers"]["ex_rdst"] = "2"
  data["correct_answers"]["ex_alu_r"] = "-1"

# Memory
  data["correct_answers"]["mem_a"] = "132"
  data["correct_answers"]["mem_wd"] = "108"
  data["correct_answers"]["mem_rdst"] = "8"

# Control Signals
  data["correct_answers"]["aluSrc"] = "0"
  data["correct_answers"]["aluOP"] = "011"
  data["correct_answers"]["regDst"] = "1"
  data["correct_answers"]["memWrite"] = "0"
  data["correct_answers"]["memRead"] = "1"

  return data