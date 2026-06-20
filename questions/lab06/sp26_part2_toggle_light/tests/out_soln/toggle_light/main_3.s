# syscall constants
PRINT_INT  = 1
PRINT_CHAR = 11

.data
.align 2
# Test 3: 3x4 non-square board, RIGHT EDGE (non-corner) toggle at (row=1,col=3),
#         num_colors=5, action=4, non-trivial initial board values.
# Purpose:
# - catch wrong stride (using num_rows instead of num_cols)
# - catch right-edge neighbor bug (should NOT update col+1)
# - catch action!=1 and mod arithmetic

# Initial board (3x4):
# Row0: 0 1 2 3
# Row1: 4 0 1 2
# Row2: 3 4 0 1
#
# Expected AFTER:
# Row0: 0 1 2 2
# Row1: 4 0 0 1
# Row2: 3 4 0 0
#
# Expected stdout:
# 0 1 2 2 4 0 0 1 3 4 0 0 

puzzle0:
  .word 3          # num_rows
  .word 4          # num_cols
  .word 5          # num_colors

  # board[0..11] (3*4) then pad
  .byte 0 1 2 3
  .byte 4 0 1 2
  .byte 3 4 0 1
  .space 244       # 256 - 12

row:        .word 1
col:        .word 3
action_num: .word 4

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
    la      $t0, puzzle0
    lw      $t1, 0($t0)      # rows
    lw      $t2, 4($t0)      # cols
    mul     $t3, $t1, $t2    # len = rows*cols
    addi    $t4, $t0, 12     # base = &board[0]
    move    $t5, $zero       # i = 0

print_loop:
    bge     $t5, $t3, print_done
    nop
    addu    $t6, $t4, $t5
    lbu     $a0, 0($t6)
    jal     print_int_and_space
    nop
    addi    $t5, $t5, 1
    j       print_loop
    nop

print_done:
    jal     print_newline
    nop

    jal     fix_stack
    nop
    lw      $ra, 0($sp)
    addi    $sp, $sp, 4
    jr      $ra
    nop
