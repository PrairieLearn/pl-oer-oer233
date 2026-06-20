# Example solution is helpful for debugging your question
# m = n + p
# m is in $12
# n is in $13
# p is in $14
.globl  mips_asm
mips_asm:
  add   $12, $13, $14  # m = n + p
  jr    $ra

# Below is an example solution for 
# m = (n | p) | !(m & p)
# Use the extra registers ($8-$11) to not reassign m.

#.globl mips_asm
#mips_asm:
#  and  $8, $12, $14  # temp register = m & p
#  nor  $8, $8, 0     # equivalent to: not (temp or 0) = not temp
#  or   $12, $13, $14 # n or p
#  or   $12, $12, $8  # 'or' the two computed values
#  jr   $ra