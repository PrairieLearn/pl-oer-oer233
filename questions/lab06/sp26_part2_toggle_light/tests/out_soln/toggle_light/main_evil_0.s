# syscall constants
PRINT_INT    = 1
PRINT_CHAR   = 11
PRINT_STRING = 4

.data
.align 2
# Test 0: 3x3 board, all zeros, center toggle (row=1,col=1,action=1), num_colors=2
# Expected AFTER printed as int-space stream:
# 0 1 0 1 1 1 0 1 0 

puzzle0:
  .word 3          # num_rows (offset 0)
  .word 3          # num_cols (offset 4)
  .word 2          # num_colors (offset 8)
  .space 256       # board bytes (offset 12), MAX_GRIDSIZE*MAX_GRIDSIZE

row:        .word 1
col:        .word 1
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
    # protect stack / ra
    addi    $sp, $sp, -4
    sw      $ra, 0($sp)
    sw      $sp, stack_ptr

    jal     set_saved_registers
    nop

    ####################################################################
    # Code for calling test case goes here
    ####################################################################
    lw      $a0, row         # row
    lw      $a1, col         # col
    la      $a2, puzzle0     # &puzzle0
    lw      $a3, action_num  # action_num
    jal     toggle_light
    nop

    ####################################################################
    # Print result to the terminal and compare with "correct" from server.py
    ####################################################################
    # print board[0 .. rows*cols-1] as "int space" stream
    la      $t0, puzzle0
    lw      $t1, 0($t0)      # rows
    lw      $t2, 4($t0)      # cols
    mul     $t3, $t1, $t2    # len = rows*cols
    addi    $t4, $t0, 12     # base = &board[0]
    move    $t5, $zero       # i = 0

print_loop:
    bge     $t5, $t3, print_done
    nop
    addu    $t6, $t4, $t5    # addr = base + i
    lbu     $a0, 0($t6)      # unsigned byte -> int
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
    jal     check_saved_registers
    nop

    # restore and return
    lw      $ra, 0($sp)
    addi    $sp, $sp, 4
    jr      $ra
    nop
