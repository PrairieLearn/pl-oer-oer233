.text
.globl  st_array
st_array:
  mul $t1, $a1, 4
  add $t1, $t1, $a0
  sw  $t0, 0($t1)
  jr  $ra