# Example solution is helpful for debugging your question
.globl  increment
increment:
    move $t0, $a0       # trav = t0 = head
loop:
    beq $t0, $zero, endloop
    lw  $t1, 0($t0)     # trav->data
    lw  $t2, 0($t1)     # *(trav->data)
    add $t2, $t2, $a1   # increment
    sw  $t2, 0($t1)     # save
    lw  $t0, 4($t0)
    j   loop
endloop:
    jr  $ra