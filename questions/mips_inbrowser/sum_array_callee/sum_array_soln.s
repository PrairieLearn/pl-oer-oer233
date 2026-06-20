# Example solution is helpful for debugging your question
.globl  sum_array
sum_array:
  sub   $sp, $sp, 8
  sw    $s0, 0($sp)
  sw    $s1, 4($sp)
  li    $s0, 0       # int i = 0
  li    $v0, 0       # int sum = 0
for_sum:
  bge   $s0, $a1, done_for_sum
  lw    $s1, 0($a0)   # a[i]
  add   $v0, $v0, $s1 # sum += a[i]
  add   $s0, $s0, 1   # i++
  add   $a0, $a0, 4   # increment a[] pointer
  j     for_sum
done_for_sum:
  jr    $ra