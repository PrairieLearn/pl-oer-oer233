.text
.globl  st_array
st_array:
  sb  $t0, 9($a0) # assume idx = 9
  jr  $ra