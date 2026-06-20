.data
.align 2
# Test case 0
test0_src:  .word 1 2 25
test0_slen: .word 3
test0_dst:  .space 76

.text
.globl  hash_copy
hash_copy: 
  sub   $sp, $sp, 24          # allocate stack
  sw    $ra, 0($sp)           # save return address
  # save s registers for later
  sw    $s0, 4($sp)           
  sw    $s1, 8($sp)
  sw    $s2, 12($sp)
  sw    $s3, 16($sp)
  sw    $s4, 20($sp)

  # move arguments to $s registers
  move  $s0, $a0              
  move  $s1, $a1
  move  $s2, $a2

  li    $s3, 0                # i = 0
hc_for:
  bge   $s3, $s1, hc_return   # i < n
  mul   $t0, $s3, 4           # i * 4 for int
  add   $t0, $t0, $s0         # &src[i]
  lw    $s4, 0($t0)           # src[i]

  # hash(src[i])
  move  $a0, $s4
  jal   hash
  mul   $t0, $v0, 4
  add   $t0, $t0, $s2
  sw    $s4, 0($t0)
  add   $s3, $s3, 1
  j     hc_for

hc_return:
  lw    $ra, 0($sp)           # restore return address
  # restore s registers
  lw    $s0, 4($sp)
  lw    $s1, 8($sp)
  lw    $s2, 12($sp)
  lw    $s3, 16($sp)
  lw    $s4, 20($sp)
  add   $sp, $sp, 24          # deallocate stack
  jr    $ra                   # return