# word test
# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

# Place data for test case here
# Do not touch anything else until the main function
.data
.align 2
# Test case 0
# The elements are defined in student's code
test0_array: .word 0 0 0 0 0
# Test case 1
test1_array: .word 0 0 0

.align 2
stack_ptr: .word 0


.text
    nop     #START main.s
    nop

# Until you get to main, the following are useful helper functions
# for creating the output you need to compare with "correct" from
# server.py.

# print char and space ##################################################
#
# argument $a0: number to print
# returns       nothing

print_char_and_space:
    li      $v0, PRINT_CHAR  # load the syscall option for printing ints
    syscall         # print the number

    li      $a0, ' '        # print a blank space
    li      $v0, PRINT_CHAR # load the syscall option for printing chars
    syscall         # print the char

    jr      $ra     # return to the calling procedure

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
#  this will test 'increment
#
#########################################################################

.globl main
main:
    # allocate stack frame
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    # Code for calling test case 0 goes here
    la  $t3, test0_array              #$t3 now have arr_ptr
    la  $t4, test0_first              #$t4 have &first
    sw  $t4, 0($t3)             #*(arr_ptr) = &first
    la  $t4, test0_second             #$t4 have &second
    add $t3, $t3, 4
    sw  $t4, 0($t3)           #*(arr_ptr + 1) = &second
    la  $t4, test0_third              #$t4 have &third
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 2) = &third
    la  $t4, test0_fourth              #$t4 have &fourth
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 3) = &fourth
    la  $t4, test0_fifth              #$t4 have &fifth
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 4) = &fifth

    la      $a0, test0_array
    add     $a1, $0, 5
    jal     double   # calls the student's code
    # Print result to the terminal and compare with "correct" from server.py
    move      $a0, $v0
    jal     print_int_and_space
    jal     print_newline

    # Code for calling test case 1 goes here
    la  $t3, test1_array              #$t3 now have arr_ptr
    la  $t4, test1_first              #$t4 have &first
    sw  $t4, 0($t3)             #*(arr_ptr) = &first
    la  $t4, test1_second             #$t4 have &second
    add $t3, $t3, 4
    sw  $t4, 0($t3)           #*(arr_ptr + 1) = &second
    la  $t4, test1_third              #$t4 have &third
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 2) = &third

    la      $a0, test1_array
    add     $a1, $0, 3
    jal     double   # calls the student's code
    # Print result to the terminal and compare with "correct" from server.py
    move      $a0, $v0
    jal     print_int_and_space
    jal     print_newline

    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
