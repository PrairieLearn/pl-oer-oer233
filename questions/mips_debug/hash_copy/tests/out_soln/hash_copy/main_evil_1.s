# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

# Place data for test case here
# Do not touch anything else until the main function
.data
src:  .word 22 484 135 1150     # you may modify
slen: .word 4                   # you may modify
dst:  .space 76                 # don't modify this
capacity: .word 19

null_str: .asciiz "(null) "
.align 2
stack_ptr: .word 0
saved_good: .asciiz "yes-saved\n"
saved_bad: .asciiz "no-saved\n"
stack_good: .asciiz "yes-stack\n"
stack_bad: .asciiz "no-stack\n"


.text
# print int and space ##################################################
#
# argument $a0: number to print
# returns       nothing

print_int_and_space:
    li      $v0, PRINT_INT  # load the syscall option for printing ints
    syscall         # print the number

    li      $a0, ' '        # print a blank space
    li      $v0, PRINT_CHAR # load the syscall option for printing chars
    syscall         # print the char
    
    jr      $ra     # return to the calling procedure

# print string ########################################################
#
# argument $a0: string to print
# returns       nothing

print_string:
    li      $v0, PRINT_STRING   # print string command
    syscall                 # string is in $a0
    jr      $ra

# print string and space ###############################################
#
# argument $a0: string to print
# returns       nothing

print_string_and_space:
    li      $v0, PRINT_STRING   # print string command
    syscall                 # string is in $a0
    li      $a0, ' '        # print a blank space
    li      $v0, PRINT_CHAR # load the syscall option for printing chars
    syscall         # print the char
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


# print int array ########################################################
#
# argument $a0: int array to print
# argument $a1: length of array
# returns       nothing
print_int_array:
    sub     $sp, $sp, 16
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)
    sw      $s1, 8($sp)
    sw      $s2, 12($sp)
    move    $s0, $a0
    move    $s1, $a1
    move    $s2, $0

pia_loop:
    bge     $s2, $s1, pia_end
    mul     $t0, $s2, 4
    add     $t0, $t0, $s0
    lw      $a0, 0($t0)
    jal     print_int_and_space
    add     $s2, $s2, 1
    j       pia_loop
pia_end:
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    lw      $s2, 12($sp)
    add     $sp, $sp, 16
    jr      $ra

# print char array ########################################################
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
    add     $t0, $s0, $s2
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


# main function ########################################################
#
#  this will test 'hash_copy
#
#########################################################################
.globl main
main:
    # allocate stack frame
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    jal     set_saved_registers  #places data in the $s registers for evil case


    # Code for calling test case 0 goes here
    la      $a0, src
    lw      $a1, slen
    la      $a2, dst
    jal     hash_copy  # calls the student's code

    # Print result to the terminal and compare with "correct" from server.py
    la      $a0, dst
    lw      $a1, capacity
    jal     print_int_array
    jal     print_newline

    jal     fix_stack              # in case student destroyed the stack pointer
    jal     check_saved_registers  # checks whether $s registers are correct

    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra

hash:
    lw      $t0, capacity
    rem     $v0, $a0, 19
    add     $v0, $v0, 19
    rem     $v0, $v0, 19
    li      $t0, 0xdeadbeef
    li      $t1, 0xdeadbeef
    li      $t2, 0xdeadbeef
    li      $t3, 0xdeadbeef
    li      $t4, 0xdeadbeef
    li      $t5, 0xdeadbeef
    li      $t6, 0xdeadbeef
    li      $t7, 0xdeadbeef
    li      $t8, 0xdeadbeef
    li      $t9, 0xdeadbeef
    li      $a0, 0xdeadbeef
    li      $a1, 0xdeadbeef
    li      $a2, 0xdeadbeef
    li      $a3, 0xdeadbeef

    jr      $ra