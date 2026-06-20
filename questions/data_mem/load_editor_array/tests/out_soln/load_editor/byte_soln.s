.text
.globl  ld_array
ld_array:
  add $t1, $a1, $a0
  lb  $t0, 0($t1)
  jr  $ra