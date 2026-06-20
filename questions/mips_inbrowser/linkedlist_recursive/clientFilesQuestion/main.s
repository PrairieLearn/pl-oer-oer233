# word test
# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

# Place data for test case here
# Do not touch anything else until the main function
.data
.align 2

# Linked list node data defined in student's code.
# We're fixing the size of the list because otherwise
# we'll need to dynamically allocate storage.
#
# Below are the rest of the data structures needed for linked list.
# Each pair in the list represents a node struct, where the first
# element is pointer to the data, and second is the next pointer.

# Test case 0 is 4 nodes
test0_head:
    .word 0 0
    .word 0 0
    .word 0 0
    .word 0 0

# Test case 1 is 1 node
test1_head:
    .word 0 0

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

# function ########################################################
#
#  this will initialized the linkedlist
#
#########################################################################
init_linkedlist:
    # Setup test case 0
    la      $t0, test0_head
    la      $t1, test0_data
    add     $t2, $t0, 8
    sw      $t1, 0($t0)         # node1->data = &data[0]
    sw      $t2, 4($t0)         # node1->next = &node2
    add     $t1, $t1, 4
    add     $t2, $t2, 8
    sw      $t1, 8($t0)         # node2->data = &data[1]
    sw      $t2, 12($t0)        # node2->next = &node3
    add     $t1, $t1, 4
    add     $t2, $t2, 8
    sw      $t1, 16($t0)        # node3->data = &data[2]
    sw      $t2, 20($t0)        # node3->next = &node4
    add     $t1, $t1, 4
    sw      $t1, 24($t0)        # node4->data = &data[3]
    sw      $0,  28($t0)        # node4->next = null

    # Setup test case 1
    la      $t0, test1_head
    la      $t1, test1_data
    sw      $t1, 0($t0)         # node1->data = &data[0]
    sw      $0,  4($t0)         # node1->next = null

    jr      $ra

# function ########################################################
#
#  this will print the linkedlist
#
#########################################################################
print_linkedlist:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)

    move    $t0, $a0
pl_while:
    beq $t0, $0, pl_end
    lw      $t1, 0($t0)         #$t2 have node->data
    lw      $a0, 0($t1)         #$t2 have *(node->data)
    jal     print_int_and_space
    lw      $t0, 4($t0)         #$t1 have node->next
    j       pl_while
pl_end:
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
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

    # init linkedlist
    jal     init_linkedlist

    # Code for calling test case 0 goes here
    la      $a0, test0_head
    la      $a1, test0_value
    lw      $a1, 0($a1)
    jal     increment   # calls the student's code
    # Print result to the terminal and compare with "correct" from server.py
    la      $a0, test0_head
    jal     print_linkedlist
    jal     print_newline

    # Code for calling test case 1 goes here
    la      $a0, test1_head
    la      $a1, test1_value
    lw      $a1, 0($a1)
    jal     increment   # calls the student's code
    # Print result to the terminal and compare with "correct" from server.py
    la      $a0, test1_head
    jal     print_linkedlist
    jal     print_newline

    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
 
