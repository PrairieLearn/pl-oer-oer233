.text
.globl  st_array
st_array:
  li  $t1, 9        # assume idx = 9
  mul $t1, $t1, 4
  add $t1, $t1, $a0
  sw  $t0, 0($t1)
  jr  $ra