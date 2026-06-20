# Example solution is helpful for debugging your question
.globl  sum_array
sum_array:
  li    $t0, 0       # int i = 0
  li    $v0, 0       # int sum = 0
for_sum:
  bge   $t0, $a1, done_for_sum
  lw    $t2, 0($a0)   # a[i]
  add   $v0, $v0, $t2 # sum += a[i]
  add   $t0, $t0, 1   # i++
  add   $a0, $a0, 4   # increment a[] pointer
  j     for_sum
done_for_sum:
  jr    $ra