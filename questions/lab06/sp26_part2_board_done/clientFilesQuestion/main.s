# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11

.data
.align 2
stack_ptr:  .word 0

.text
    nop     #START main.s
    nop

print_int_and_space:
    li      $v0, PRINT_INT
    syscall
    li      $a0, ' '
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra

print_newline:
    li      $a0, '\n'
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra

fix_stack:
    lw      $sp, stack_ptr
    jr      $ra


.globl main
main:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)
    sw      $sp, stack_ptr

    # Call board_done(num_rows, num_cols, board)
    # NOTE: num_rows/num_cols/board are defined in board_done.s (student file)
    lw      $a0, num_rows
    lw      $a1, num_cols
    la      $a2, board
    jal     board_done

    # Print return value
    move    $a0, $v0
    jal     print_int_and_space
    jal     print_newline

    jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
