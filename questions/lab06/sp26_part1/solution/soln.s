# zero_board(int num_rows, int num_cols, unsigned char* solution)
# $a0 = num_rows
# $a1 = num_cols
# $a2 = solution pointer

.globl zero_board
zero_board:
    li      $t0, 0              # row = 0

row_loop:
    bge     $t0, $a0, done      # if row >= num_rows, exit
    li      $t1, 0              # col = 0

col_loop:
    bge     $t1, $a1, next_row  # if col >= num_cols, next row

    # Calculate index: row * num_cols + col
    mul     $t2, $t0, $a1       # t2 = row * num_cols
    add     $t2, $t2, $t1       # t2 = row * num_cols + col
    add     $t3, $a2, $t2       # t3 = &solution[row * num_cols + col]
    sb      $zero, 0($t3)       # solution[index] = 0

    addi    $t1, $t1, 1         # col++
    j       col_loop

next_row:
    addi    $t0, $t0, 1         # row++
    j       row_loop

done:
    jr      $ra
