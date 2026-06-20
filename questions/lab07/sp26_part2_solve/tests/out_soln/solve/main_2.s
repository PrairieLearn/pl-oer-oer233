# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11

.data
.align 2
# Test 2: 3x3 board [0,1,0,1,1,1,0,1,0], num_colors=2
# Created by toggling center cell (1,1) on all-zero board
puzzle:
   .word 3       # num_rows
   .word 3       # num_cols
   .word 2       # num_colors
   .byte 0 1 0 1 1 1 0 1 0  # board
   .space 247    # rest of board (256-9)
solution:
   .space 256    # solution
row: .word 0
col: .word 0

.space 20
.align 2
stack_ptr: .word 0


.text
    nop
    nop

print_int_and_space:
    li      $v0, PRINT_INT
    syscall
    li      $a0, ' '
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra

print_char_array:
    sub     $sp, $sp, 16
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)
    sw      $s1, 8($sp)
    sw      $s2, 12($sp)
    move    $s0, $a0
    move    $s1, $a1
    move    $s2, $0
pca_loop:
    bge     $s2, $s1, pca_end
    add     $t0, $s2, $s0
    lbu     $a0, 0($t0)
    jal     print_int_and_space
    add     $s2, $s2, 1
    j       pca_loop
pca_end:
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    lw      $s2, 12($sp)
    add     $sp, $sp, 16
    jr      $ra

print_newline:
    li      $a0, '\n'
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra

fix_stack:
    lw      $sp, stack_ptr
    jr      $ra

# board_done
board_done:
    li      $t0, 0
bd_row_loop:
    bge     $t0, $a0, bd_all_zero
    li      $t1, 0
bd_col_loop:
    bge     $t1, $a1, bd_next_row
    mul     $t2, $t0, $a1
    add     $t2, $t2, $t1
    add     $t3, $a2, $t2
    lbu     $t4, 0($t3)
    bne     $t4, $0, bd_found_nonzero
    addi    $t1, $t1, 1
    j       bd_col_loop
bd_next_row:
    addi    $t0, $t0, 1
    j       bd_row_loop
bd_found_nonzero:
    li      $v0, 0
    jr      $ra
bd_all_zero:
    li      $v0, 1
    jr      $ra

# toggle_light
toggle_light:
    lw      $t0, 0($a2)
    lw      $t1, 4($a2)
    lw      $t2, 8($a2)
    add     $t3, $a2, 12
    mul     $t4, $a0, $t1
    add     $t4, $t4, $a1
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
    ble     $a0, $0, tl_skip_up
    sub     $t4, $a0, 1
    mul     $t4, $t4, $t1
    add     $t4, $t4, $a1
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_up:
    ble     $a1, $0, tl_skip_left
    mul     $t4, $a0, $t1
    sub     $t7, $a1, 1
    add     $t4, $t4, $t7
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_left:
    sub     $t7, $t0, 1
    bge     $a0, $t7, tl_skip_down
    add     $t4, $a0, 1
    mul     $t4, $t4, $t1
    add     $t4, $t4, $a1
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_down:
    sub     $t7, $t1, 1
    bge     $a1, $t7, tl_skip_right
    mul     $t4, $a0, $t1
    add     $t8, $a1, 1
    add     $t4, $t4, $t8
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_right:
    jr      $ra


.globl main
main:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)
    sw      $sp, stack_ptr

    la      $a0, puzzle
    la      $a1, solution
    lw      $a2, row
    lw      $a3, col
    jal     solve

    move    $a0, $v0
    jal     print_int_and_space

    la      $t0, puzzle
    lw      $t1, 0($t0)
    lw      $t2, 4($t0)
    mul     $a1, $t1, $t2
    la      $a0, solution
    jal     print_char_array

    jal     print_newline

    jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
