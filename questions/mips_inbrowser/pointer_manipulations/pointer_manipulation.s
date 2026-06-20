# Example solution is helpful for debugging your question
.globl  ptr_fun
ptr_fun:
  lw    $t0, 0($a0)  # int a = *xp
  lw    $t1, 0($a1)  # int b = *yp

  add   $t2, $t0, $t1   # a + b
  sub		$t3, $t0, $t1	  # a - b

  sw    $t2, 0($a0)  # *xp = *xp + *yp
  sw    $t3, 0($a1)  # *yp = *xp - *yp
  jr    $ra
