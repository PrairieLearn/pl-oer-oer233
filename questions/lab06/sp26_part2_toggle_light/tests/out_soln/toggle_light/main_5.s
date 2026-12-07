# syscall constants
PRINT_INT  = 1
PRINT_CHAR = 11

.data
.align 2
# Test 5: 3x3 board, corner toggle at (row=0,col=0),
#         num_colors=2, action=1, guard words around puzzle.
# Purpose:
# - catch writes outside the puzzle struct
#
# Expected stdout:
# 3 3 2 287454020 1432778632 1 1 0 1 0 0 0 0 0 

guard_before: .word 0x11223344

puzzle0:
  .word 3          # num_rows
  .word 3          # num_cols
  .word 2          # num_colors
  .byte 0 0 0
  .byte 0 0 0
  .byte 0 0 0
  .space 247       # rest of 256-byte board

guard_after:  .word 0x55667788

row:        .word 0
col:        .word 0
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
    # printout: num_rows num_cols num_colors guard_before guard_after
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

    lw      $a0, guard_before
    jal     print_int_and_space
    nop
    lw      $a0, guard_after
    jal     print_int_and_space
    nop

    # Print first 9 board bytes (optional but nice to show)
    la      $t0, puzzle0
    addi    $t4, $t0, 12     # board base
    li      $t3, 9
    move    $t5, $zero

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