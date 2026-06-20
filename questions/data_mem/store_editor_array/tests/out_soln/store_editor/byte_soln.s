.text
.globl  st_array
st_array:
  add $t1, $a1, $a0
  sb  $t0, 0($t1)
  jr  $ra