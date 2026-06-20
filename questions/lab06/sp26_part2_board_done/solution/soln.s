 li      $t0, 0

row_loop:
    bge     $t0, $a0, all_zero
    li      $t1, 0

col_loop:
    bge     $t1, $a1, next_row

    mul     $t2, $t0, $a1
    add     $t2, $t2, $t1
    add     $t3, $a2, $t2

    lbu     $t4, 0($t3)
    bne     $t4, $0, found_nonzero

    addi    $t1, $t1, 1
    j       col_loop

next_row:
    addi    $t0, $t0, 1
    j       row_loop

found_nonzero:
    li      $v0, 0
    jr      $ra

all_zero:
    li      $v0, 1
    jr      $ra