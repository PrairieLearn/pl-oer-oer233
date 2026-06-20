.text
.globl  recur
recur:

    bne     $a0, $0, skip_if
    li      $v0, 1
    jr      $ra
skip_if:
    sub     $sp, $sp, 4     # allocate stack
    sw      $ra, 0($sp)     # save $ra on stack

    sub     $a0, $a0, 1
    jal     recur
    mul     $v0, $v0, 2
    add     $v0, $v0, 5
    
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    
    jr      $ra