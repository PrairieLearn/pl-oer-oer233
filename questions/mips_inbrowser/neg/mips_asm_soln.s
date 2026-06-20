# Example solution is helpful for debugging your question
# m = n + p
# m is in $12
# n is in $13
# p is in $14
.globl  mips_asm
mips_asm:
  sub   $12, $0, $12  # m = -m
  jr    $ra
