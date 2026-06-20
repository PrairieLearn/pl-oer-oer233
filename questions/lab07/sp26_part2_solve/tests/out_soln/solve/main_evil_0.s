# main_evil_0.s - Evil harness for solve (checks $sp and $s0-$s7)
PRINT_INT    = 1
PRINT_CHAR   = 11
PRINT_STRING = 4

.data
.align 2
# Test 0: 1x1 board [1], num_colors=2 -> solve by toggling once
puzzle:
   .word 1       # num_rows
   .word 1       # num_cols
   .word 2       # num_colors
   .byte 1       # board[0] = 1
   .space 255    # rest of board
solution:
   .space 256    # solution
row: .word 0
col: .word 0

.space 20
.align 2
stack_ptr:  .word 0

saved_good: .asciiz "yes-saved\n"
saved_bad:  .asciiz "no-saved\n"
stack_good: .asciiz "yes-stack\n"
stack_bad:  .asciiz "no-stack\n"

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
    li      $a0, 0xdeadbeef
    li      $a1, 0xdeadbeef
    li      $a2, 0xdeadbeef
    li      $a3, 0xdeadbeef
    li      $v1, 0xdeadbeef
    li      $t6, 0xdeadbeef
    li      $t7, 0xdeadbeef
    li      $t8, 0xdeadbeef
    li      $t9, 0xdeadbeef
    jr      $ra
bd_all_zero:
    li      $v0, 1
    li      $a0, 0xdeadbeef
    li      $a1, 0xdeadbeef
    li      $a2, 0xdeadbeef
    li      $a3, 0xdeadbeef
    li      $v1, 0xdeadbeef
    li      $t6, 0xdeadbeef
    li      $t7, 0xdeadbeef
    li      $t8, 0xdeadbeef
    li      $t9, 0xdeadbeef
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
    li      $a0, 0xdeadbeef
    li      $a1, 0xdeadbeef
    li      $a2, 0xdeadbeef
    li      $a3, 0xdeadbeef
    li      $v0, 0xdeadbeef
    li      $v1, 0xdeadbeef
    li      $t9, 0xdeadbeef
    jr      $ra

# set $s regs to sentinel
set_saved_registers:
    li      $s0, 0xcafebabe
    li      $s1, 0xcafebabe
    li      $s2, 0xcafebabe
    li      $s3, 0xcafebabe
    li      $s4, 0xcafebabe
    li      $s5, 0xcafebabe
    li      $s6, 0xcafebabe
    li      $s7, 0xcafebabe
    jr      $ra

# print yes-saved / no-saved depending on whether $s regs preserved
check_saved_registers:
    li      $v0, PRINT_STRING
    bne     $s0, 0xcafebabe, csr_bad
    bne     $s1, 0xcafebabe, csr_bad
    bne     $s2, 0xcafebabe, csr_bad
    bne     $s3, 0xcafebabe, csr_bad
    bne     $s4, 0xcafebabe, csr_bad
    bne     $s5, 0xcafebabe, csr_bad
    bne     $s6, 0xcafebabe, csr_bad
    bne     $s7, 0xcafebabe, csr_bad
    la      $a0, saved_good
    syscall
    jr      $ra
csr_bad:
    la      $a0, saved_bad
    syscall
    jr      $ra

# print yes-stack / no-stack, then restore $sp from stack_ptr
fix_stack:
    li      $v0, PRINT_STRING
    lw      $t0, stack_ptr
    beq     $t0, $sp, fs_good
    la      $a0, stack_bad
    syscall
    j       fs_cont
fs_good:
    la      $a0, stack_good
    syscall
fs_cont:
    lw      $sp, stack_ptr
    jr      $ra


.globl main
main:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)
    sw      $sp, stack_ptr

    jal     set_saved_registers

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
    jal     check_saved_registers

    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
