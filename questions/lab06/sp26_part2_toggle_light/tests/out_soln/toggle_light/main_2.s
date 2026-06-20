# syscall constants
PRINT_INT  = 1
PRINT_CHAR = 11

.data
.align 2
# Test 3: 6x5 board, TOP EDGE (non-corner) toggle at (row=0,col=2),
#         num_colors=3, action=2, non-zero initial board values.
# Expected AFTER (matrix):
# 0 0 1 2 0
# 0 0 1 0 0
# 0 0 0 0 0
# 0 0 0 0 0
# 0 0 0 0 0
# 0 0 0 0 1
# Expected stdout (flat int-space stream):
# 0 0 1 2 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 

puzzle0:
  .word 6          # num_rows
  .word 5          # num_cols
  .word 3          # num_colors

  # board[0..29] (6*5). Non-zero seeds to test mod/add logic.
  # Row0: 0 1 2 0 0
  # Row1: 0 0 2 0 0
  # Row2: 0 0 0 0 0
  # Row3: 0 0 0 0 0
  # Row4: 0 0 0 0 0
  # Row5: 0 0 0 0 1   (unrelated cell should remain unchanged)
  .byte 0 1 2 0 0
  .byte 0 0 2 0 0
  .byte 0 0 0 0 0
  .byte 0 0 0 0 0
  .byte 0 0 0 0 0
  .byte 0 0 0 0 1
  .space 226        # pad to 256 bytes total

row:        .word 0
col:        .word 2
action_num: .word 2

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
    # protect stack / ra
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

    # restore and return
    jal     fix_stack
    nop
    lw      $ra, 0($sp)
    addi    $sp, $sp, 4
    jr      $ra
    nop
