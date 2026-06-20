# word test
# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

# Place data for test case here
# Do not touch anything else until the main function
.data
.align 2
#test case 0
m0:  .word 0
n0:  .word 5
p0:  .word 6
q0:  .word 1

#test case 1
m1:  .word 0
n1:  .word -8
p1:  .word 15
q1:  .word -1

null_str: .asciiz "(null) "
.align 2
stack_ptr: .word 0


.text
    nop     #START main.s
    nop

# Until you get to main, the following are useful helper functions
# for creating the output you need to compare with "correct" from
# server.py.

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

fix_stack:
    lw      $sp, stack_ptr
    jr      $ra

# main function ########################################################
#
#  this will test mips_asm
#
#########################################################################
.globl main
main:
    # allocate stack frame
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    # Code for calling test case goes here
    la      $a0, m0
    lw      $12, 0($a0)
    la      $a0, n0
    lw      $13, 0($a0)
    la      $a0, p0
    lw      $14, 0($a0)
    la      $a0, q0
    lw      $15, 0($a0)
    jal     mips_asm  # calls the student's code

    # Print result to the terminal and compare with "correct" from server.py
    # print_int_and_space prints the contents of register $a0
    move    $a0, $12            # m is in $12
    jal     print_int_and_space
    move    $a0, $13            # n is in $13
    jal     print_int_and_space
    move    $a0, $14            # p is in $14
    jal     print_int_and_space
    move    $a0, $15            # m is in $15
    jal     print_int_and_space
    jal     print_newline

    la      $a0, m1
    lw      $12, 0($a0)
    la      $a0, n1
    lw      $13, 0($a0)
    la      $a0, p1
    lw      $14, 0($a0)
    la      $a0, q1
    lw      $15, 0($a0)
    jal     mips_asm  # calls the student's code

    # Print result to the terminal and compare with "correct" from server.py
    # print_int_and_space prints the contents of register $a0
    move    $a0, $12            # m is in $12
    jal     print_int_and_space
    move    $a0, $13            # n is in $13
    jal     print_int_and_space
    move    $a0, $14            # p is in $14
    jal     print_int_and_space
    move    $a0, $15            # m is in $15
    jal     print_int_and_space
    jal     print_newline


    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
