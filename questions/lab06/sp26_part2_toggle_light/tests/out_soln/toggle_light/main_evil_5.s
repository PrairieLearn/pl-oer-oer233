# syscall constants
PRINT_INT    = 1
PRINT_CHAR   = 11
PRINT_STRING = 4

.data
.align 2
# Test 5 (evil): 3x3 board with guard words around puzzle struct.
# Purpose:
# - detect illegal overwrite outside puzzle data
# - detect illegal saved-register and stack-pointer usage
#
# Expected stdout line 1:
# 3 3 2 287454020 1432778632
# Expected stdout line 2:
# 1 1 0 1 0 0 0 0 0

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
    nop

print_newline:
    li      $a0, '\n'
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra
    nop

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
    nop

check_saved_registers:
    li      $v0, PRINT_STRING
    bne     $s0, 0xcafebabe, csr_mod
    bne     $s1, 0xcafebabe, csr_mod
    bne     $s2, 0xcafebabe, csr_mod
    bne     $s3, 0xcafebabe, csr_mod
    bne     $s4, 0xcafebabe, csr_mod
    bne     $s5, 0xcafebabe, csr_mod
    bne     $s6, 0xcafebabe, csr_mod
    bne     $s7, 0xcafebabe, csr_mod
    la      $a0, saved_good
    syscall
    jr      $ra
    nop
csr_mod:
    la      $a0, saved_bad
    syscall
    jr      $ra
    nop

fix_stack:
    li      $v0, PRINT_STRING
    lw      $t0, stack_ptr
    beq     $t0, $sp, fs_good
    nop
    la      $a0, stack_bad
    syscall
    j       fs_cont
    nop
fs_good:
    la      $a0, stack_good
    syscall
fs_cont:
    lw      $sp, stack_ptr
    jr      $ra
    nop

.globl main
main:
    addi    $sp, $sp, -4
    sw      $ra, 0($sp)
    sw      $sp, stack_ptr

    jal     set_saved_registers
    nop

    # call toggle_light(row, col, &puzzle0, action_num)
    lw      $a0, row
    lw      $a1, col
    la      $a2, puzzle0
    lw      $a3, action_num
    jal     toggle_light
    nop

    # print puzzle header + guard words
    la      $t9, puzzle0
    lw      $a0, 0($t9)
    jal     print_int_and_space
    nop
    lw      $a0, 4($t9)
    jal     print_int_and_space
    nop
    lw      $a0, 8($t9)
    jal     print_int_and_space
    nop

    lw      $a0, guard_before
    jal     print_int_and_space
    nop
    lw      $a0, guard_after
    jal     print_int_and_space
    nop

    # print first 9 board bytes
    addi    $t0, $t9, 12
    li      $t1, 0
    li      $t2, 9
print_board9:
    bge     $t1, $t2, print_done
    nop
    lbu     $a0, 0($t0)
    jal     print_int_and_space
    nop
    addi    $t0, $t0, 1
    addi    $t1, $t1, 1
    j       print_board9
    nop

print_done:
    jal     print_newline
    nop

    jal     fix_stack
    nop
    jal     check_saved_registers
    nop

    lw      $ra, 0($sp)
    addi    $sp, $sp, 4
    jr      $ra
    nop
