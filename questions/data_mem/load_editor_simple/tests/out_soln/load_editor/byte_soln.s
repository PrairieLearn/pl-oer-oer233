.text
.globl  ld_array
ld_array:
  lb  $t0, 9($a0) # assume idx = 9
  jr  $ra