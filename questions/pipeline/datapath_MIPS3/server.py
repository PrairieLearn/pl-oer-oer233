import string

def generate(data):

  # Instruction Decode
  data["correct_answers"]["id_ra1"] = "4"
  data["correct_answers"]["id_ra2"] = "5"
  # data["correct_answers"]["id_imm"] = 
  data["correct_answers"]["id_rd"] = "2"
  data["correct_answers"]["id_rt"] = "5"
  data["correct_answers"]["id_rd1"] = "104"
  data["correct_answers"]["id_rd2"] = "105"

  # Execute
  data["correct_answers"]["ex_alu_a"] = "128"
  data["correct_answers"]["ex_alu_b_0"] = "4"
  data["correct_answers"]["ex_rrt"] = "108"
  data["correct_answers"]["ex_rd"] = "???"
  data["correct_answers"]["ex_rt"] = "8"
  data["correct_answers"]["ex_rdst"] = "8"
  data["correct_answers"]["ex_alu_r"] = "132"

# Control Signals
  data["correct_answers"]["aluSrc"] = "1"
  data["correct_answers"]["aluOP"] = "010"
  data["correct_answers"]["regDst"] = "0"


  return data