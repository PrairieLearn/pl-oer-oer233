# main_evil_0.s - Evil harness for board_done (checks $sp and $s0-$s7)
PRINT_INT    = 1
PRINT_CHAR   = 11
PRINT_STRING = 4

.data
.align 2
# 16x16 board: last cell nonzero -> expect return 0
board:
  .space 255
  .byte  1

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

# print int and space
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
    # prologue
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)
    sw      $sp, stack_ptr

    jal     set_saved_registers

    # call student's board_done
    li      $a0, 16
    li      $a1, 16
    la      $a2, board
    jal     board_done

    # print return value (this is what correct[] matches)
    move    $a0, $v0
    jal     print_int_and_space
    jal     print_newline

    # evil checks
    jal     fix_stack
    jal     check_saved_registers

    # epilogue
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
