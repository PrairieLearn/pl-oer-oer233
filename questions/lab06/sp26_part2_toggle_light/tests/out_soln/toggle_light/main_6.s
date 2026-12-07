# syscall constants
PRINT_INT  = 1
PRINT_CHAR = 11

.data
.align 2
# Test 6: 3x3 board, invalid location (row=3,col=3),
#         num_colors=2, action=1, board filled with 0xAA.
# Purpose:
# - catch missing bounds checks
#
# Expected stdout:
# 3 3 2 170 170 170 170 170 

puzzle0:
  .word 3          # num_rows
  .word 3          # num_cols
  .word 2          # num_colors
  .space 256

row:        .word 3
col:        .word 3
action_num: .word 1

.space 20
.align 2
stack_ptr: .word 0

.text
    nop
    nop

# print int + space
print_int_and_space:
    li      $v0, PRINT_INT
    syscall
    li      $a0, ' '
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra
    nop

print_newline:
    li      $a0, '\n'
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra
    nop

fix_stack:
    lw      $sp, stack_ptr
    jr      $ra
    nop

.globl main
main:
    addi    $sp, $sp, -4
    sw      $ra, 0($sp)
    sw      $sp, stack_ptr

    la      $t0, puzzle0
    addi    $t0, $t0, 12
    li      $t1, 256
    li      $t2, 0xAA
fill_board:
    sb      $t2, 0($t0)
    addi    $t0, $t0, 1
    addi    $t1, $t1, -1
    bne     $t1, $zero, fill_board
    nop

    ####################################################################
    # Code for calling test case goes here
    ####################################################################
    lw      $a0, row
    lw      $a1, col
    la      $a2, puzzle0
    lw      $a3, action_num
    jal     toggle_light
    nop

    ####################################################################
    # Print result to the terminal and compare with "correct" from server.py
    ####################################################################
    # printout header (should be 3 3 2)
    la      $a2, puzzle0
    lw      $a0, 0($a2)
    jal     print_int_and_space
    nop
    lw      $a0, 4($a2)
    jal     print_int_and_space
    nop
    lw      $a0, 8($a2)
    jal     print_int_and_space
    nop

    # Print a few board bytes that should NEVER change if input is invalid:
    # board[0], board[8] (still inside logical 3x3), board[9] (first unused),
    # board[12] (where buggy code might write for row=3,col=3), board[255] (last byte)
    lbu     $a0, 12($a2)     # board[0]
    jal     print_int_and_space
    nop
    lbu     $a0, 20($a2)     # board[8]
    jal     print_int_and_space
    nop
    lbu     $a0, 21($a2)     # board[9]
    jal     print_int_and_space
    nop
    lbu     $a0, 24($a2)     # board[12]
    jal     print_int_and_space
    nop
    lbu     $a0, 267($a2)    # board[255]
    jal     print_int_and_space
    nop
    jal     print_newline
    nop

    jal     fix_stack
    nop
    lw      $ra, 0($sp)
    addi    $sp, $sp, 4
    jr      $ra
    nop