# Example solution is helpful for debugging your question
# m = n + p
# m is in $12
# n is in $13
# p is in $14
.globl  mips_asm
mips_asm:
  add   $12, $13, $14  # m = n + p
  jr    $ra