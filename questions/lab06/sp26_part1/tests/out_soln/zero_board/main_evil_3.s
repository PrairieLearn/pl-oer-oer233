# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2
# Test case 3: 2x-1 board (negative cols - edge case)
# Array is 3x2=6 elements to detect out-of-bounds writes
# With negative cols, nothing should be zeroed
num_rows:   .word 2
num_cols:   .word -1
array_rows: .word 3         # actual array dimensions (larger than num_rows/num_cols)
array_cols: .word 2
print_len:  .word 6         # 3 * 2 = 6 (print entire array to check bounds)

solution:
  .byte  1 2                # row 0 (should remain unchanged)
  .byte  3 4                # row 1 (should remain unchanged)
  .byte  5 6                # row 2 (should remain unchanged)

.align 2
stack_ptr:  .word 0
saved_good: .asciiz "yes-saved\n"
saved_bad:  .asciiz "no-saved\n"
stack_good: .asciiz "yes-stack\n"
stack_bad:  .asciiz "no-stack\n"


.text
    nop     #START main.s
    nop

# print int and space ##################################################
#
# argument $a0: number to print
# returns       nothing
print_int_and_space:
    li      $v0, PRINT_INT  # load the syscall option for printing ints
    syscall                 # print the number

    li      $a0, ' '        # print a blank space
    li      $v0, PRINT_CHAR # load the syscall option for printing chars
    syscall                 # print the char

    jr      $ra             # return to the calling procedure


# print char array ######################################################
#
# argument $a0: char array to print
# argument $a1: length of array
# returns       nothing
print_char_array:
    sub     $sp, $sp, 16
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)
    sw      $s1, 8($sp)
    sw      $s2, 12($sp)
    move    $s0, $a0
    move    $s1, $a1
    move    $s2, $0

pca_loop:
    bge     $s2, $s1, pca_end
    add     $t0, $s2, $s0
    lb      $a0, 0($t0)
    jal     print_int_and_space
    add     $s2, $s2, 1
    j       pca_loop
pca_end:
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    lw      $s2, 12($sp)
    add     $sp, $sp, 16
    jr      $ra

# print newline ########################################################
#
# no arguments
# returns       nothing
print_newline:
    li      $a0, '\n'       # print a newline char.
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra


#
# Functions for checking callee-save and the stack.
#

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
csr_mod:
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


# main function ########################################################
#
#  this will test 'zero_board'
#
########################################################################
.globl main
main:
    # allocate stack frame
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    jal     set_saved_registers  # places data in the $s registers for evil case

    # Code for calling test case goes here
    # Call zero_board(num_rows, num_cols, solution)
    lw      $a0, num_rows   # load num_rows from memory
    lw      $a1, num_cols   # load num_cols from memory
    la      $a2, solution   # solution pointer
    jal     zero_board      # calls the student's code

    # Print result to the terminal and compare with "correct" from server.py
    # Print entire 3x2 array to verify nothing was modified
    la      $a0, solution   # pointer to board
    lw      $a1, print_len  # length = 3 * 2 = 6
    jal     print_char_array
    jal     print_newline

    jal     fix_stack              # in case student destroyed the stack pointer
    jal     check_saved_registers  # checks whether $s registers are correct

    # Clean up the stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra

