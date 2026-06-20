# Example solution is helpful for debugging your question
.globl  swap
swap:
  lw    $t0, 0($a0)  #temp = *xp
  lw    $t1, 0($a1)  #*yp
  sw    $t1, 0($a0)  #*xp = *yp
  sw    $t0, 0($a1)  #*yp = temp
  jr    $ra