        # t0=num_rows, t1=num_cols, t2=num_colors
        lw      $t0, 0($a2)
        lw      $t1, 4($a2)
        lw      $t2, 8($a2)

        # Guard invalid inputs:
        # if (row < 0 || col < 0 || row >= num_rows || col >= num_cols) return;
        blt     $a0, $zero, DONE
        blt     $a1, $zero, DONE
        slt     $t8, $a0, $t0
        beq     $t8, $zero, DONE
        slt     $t8, $a1, $t1
        beq     $t8, $zero, DONE

        # t3 = &board[0]
        addi    $t3, $a2, 12

# addr = board_base + (row*num_cols + col)
# val = (lbu(addr) + action_num) % num_colors
# sb(val, addr)

        ######## center: (row, col)
        mul     $t4, $a0, $t1
        add     $t4, $t4, $a1
        add     $t5, $t3, $t4

        lbu     $t6, 0($t5)
        add     $t6, $t6, $a3
        rem     $t6, $t6, $t2
        sb      $t6, 0($t5)

        ######## if (row > 0) : up (row-1, col)
        slt     $t8, $zero, $a0          # t8 = (0 < row)
        beq     $t8, $zero, SKIP_UP

        addi    $t9, $a0, -1
        mul     $t4, $t9, $t1
        add     $t4, $t4, $a1
        add     $t5, $t3, $t4

        lbu     $t6, 0($t5)
        add     $t6, $t6, $a3
        rem     $t6, $t6, $t2
        sb      $t6, 0($t5)

SKIP_UP:
        ######## if (col > 0) : left (row, col-1)
        slt     $t8, $zero, $a1          # t8 = (0 < col)
        beq     $t8, $zero, SKIP_LEFT

        addi    $t9, $a1, -1
        mul     $t4, $a0, $t1
        add     $t4, $t4, $t9
        add     $t5, $t3, $t4

        lbu     $t6, 0($t5)
        add     $t6, $t6, $a3
        rem     $t6, $t6, $t2
        sb      $t6, 0($t5)
SKIP_LEFT:
        ######## if (row < num_rows - 1) : down (row+1, col)
        addi    $t9, $t0, -1             # t9 = num_rows - 1
        slt     $t8, $a0, $t9            # t8 = (row < num_rows-1)
        beq     $t8, $zero, SKIP_DOWN

        addi    $t9, $a0, 1
        mul     $t4, $t9, $t1
        add     $t4, $t4, $a1
        add     $t5, $t3, $t4

        lbu     $t6, 0($t5)
        add     $t6, $t6, $a3
        rem     $t6, $t6, $t2
        sb      $t6, 0($t5)
SKIP_DOWN:
        ######## if (col < num_cols - 1) : right (row, col+1)
        addi    $t9, $t1, -1             # t9 = num_cols - 1
        slt     $t8, $a1, $t9            # t8 = (col < num_cols-1)
        beq     $t8, $zero, DONE

        addi    $t9, $a1, 1
        mul     $t4, $a0, $t1
        add     $t4, $t4, $t9
        add     $t5, $t3, $t4

        lbu     $t6, 0($t5)
        add     $t6, $t6, $a3
        rem     $t6, $t6, $t2
        sb      $t6, 0($t5)

DONE:
        jr      $ra
