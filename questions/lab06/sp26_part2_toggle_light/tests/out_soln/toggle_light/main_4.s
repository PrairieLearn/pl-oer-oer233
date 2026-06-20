# syscall constants
PRINT_INT  = 1
PRINT_CHAR = 11

.data
.align 2
# Test 4: 4x4 board, center toggle at (row=2,col=2),
#         num_colors=4, action=7 (tests large action + mod arithmetic).
# Purpose:
# - catch forgetting modulo or assuming action==1
# - catch incorrect byte loads/stores that may corrupt neighbors

# Initial board (4x4):
# 0 1 2 3
# 1 2 3 0
# 2 3 0 1
# 3 0 1 2
#
# action=7, num_colors=4 => add 3 mod 4
# Expected AFTER:
# 0 1 2 3
# 1 2 2 0
# 2 2 3 0
# 3 0 0 2
#
# Expected stdout:
# 0 1 2 3 1 2 2 0 2 2 3 0 3 0 0 2 

puzzle0:
  .word 4          # num_rows
  .word 4          # num_cols
  .word 4          # num_colors

  # board[0..15] then pad
  .byte 0 1 2 3
  .byte 1 2 3 0
  .byte 2 3 0 1
  .byte 3 0 1 2
  .space 240       # 256 - 16

row:        .word 2
col:        .word 2
action_num: .word 7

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
    mul     $t3, $t1, $t2    # len
    addi    $t4, $t0, 12     # base
    move    $t5, $zero       # i=0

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
