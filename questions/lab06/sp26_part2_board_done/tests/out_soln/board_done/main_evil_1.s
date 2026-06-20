# main_evil_1.s - Evil harness for board_done (checks $sp and $s0-$s7)
PRINT_INT    = 1
PRINT_CHAR   = 11
PRINT_STRING = 4

.data
.align 2
# 6x5 board, nonzero at index 17 -> expect return 0
board:
  .byte  0 0 0 0 0
  .byte  0 0 0 0 0
  .byte  0 0 0 0 0
  .byte  0 0 7 0 0
  .byte  0 0 0 0 0
  .byte  0 0 0 0 0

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

print_newline:
    li      $a0, '\n'
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra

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

    li      $a0, 6
    li      $a1, 5
    la      $a2, board
    jal     board_done

    move    $a0, $v0
    jal     print_int_and_space
    jal     print_newline

    jal     fix_stack
    jal     check_saved_registers

    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
