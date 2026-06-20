# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11

.data
.align 2
# Test 5: 6x5 board, one nonzero in the middle -> expect false
# Total cells = 30; put a 7 at index 17 (0-based).
board:
  .byte  0 0 0 0 0
  .byte  0 0 0 0 0
  .byte  0 0 0 0 0
  .byte  0 0 7 0 0
  .byte  0 0 0 0 0
  .byte  0 0 0 0 0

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

    li      $a0, 6
    li      $a1, 5
    la      $a2, board
    jal     board_done

    move    $a0, $v0
    jal     print_int_and_space
    jal     print_newline

    jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
