# Example solution is helpful for debugging your question
.globl  gcd_recurse
gcd_recurse:
  bne  $a0, $a1, gcd_recurse_elif
  move $v0, $a0 #return value = num1
  jr   $ra #return from base case
gcd_recurse_elif: #handle recursive cases
  sub  $sp, $sp, 4 #allocate stack
  sw   $ra, 0($sp) #save return address to stack
  ble  $a0, $a1, gcd_recurse_else
  sub  $a0, $a0, $a1 #$a0 = num1-num2
  jal  gcd_recurse #$v0 = gcd(num1-num2, num2)
  j    clean_up
gcd_recurse_else: #handle other recursive case
  sub  $a1, $a1, $a0 #$a1 = num2-num1
  jal  gcd_recurse #$v0 = gcd(num1, num2-num1)
clean_up:
  lw   $ra, 0($sp) #restore return address from stack
  add  $sp, $sp, 4 #deallocate stack
  jr   $ra #return recursive