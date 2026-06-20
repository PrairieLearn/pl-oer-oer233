.text
.globl  ld_array
ld_array:
  mul $t1, $a1, 4
  add $t1, $t1, $a0
  lw  $t0, 0($t1)
  jr  $ra