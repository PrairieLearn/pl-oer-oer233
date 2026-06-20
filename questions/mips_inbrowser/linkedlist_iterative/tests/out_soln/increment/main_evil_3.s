# word test
# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

# Place data for test case here
# Do not touch anything else until the main function
.data
# Testcase 1
.align 2
int0_0_1:  .word 1
.align 2
int0_0_2:  .word 2
.align 2
int0_0_3:  .word 3
.align 2
int0_0_4:  .word 4

.align 2
ptr0_0_1:  .word 0
.align 2
next0_0_1:  .word 0
.align 2
ptr0_0_2:  .word 0
.align 2
next0_0_2:  .word 0
.align 2
ptr0_0_3:  .word 0
.align 2
next0_0_3:  .word 0
.align 2
ptr0_0_4:  .word 0
.align 2
next0_0_4:  .word 0
.align 2
int0_1:  .word 1

# Testcase 2
.align 2
int1_0_1:  .word 1
.align 2
ptr1_0_1:  .word 0
.align 2
next1_0_1:  .word 0
.align 2
int1_1:  .word 30

# Testcase 3
.align 2
int2_1:  .word 6

# Testcase 4
.align 2
int3_0_1:  .word 1
.align 2
ptr3_0_1:  .word 0
.align 2
next3_0_1:  .word 0
.align 2
int3_0_2:  .word 2
.align 2
ptr3_0_2:  .word 0
.align 2
next3_0_2:  .word 0
.align 2
int3_0_3:  .word 3
.align 2
ptr3_0_3:  .word 0
.align 2
next3_0_3:  .word 0
.align 2
int3_1:  .word -1

.align 2
stack_ptr: .word 0
saved_good: .asciiz "yes-saved\n"
saved_bad: .asciiz "no-saved\n"
stack_good: .asciiz "yes-stack\n"
stack_bad: .asciiz "no-stack\n"


.text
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


# function ########################################################
#
#  this will initialized the linkedlist
#
#########################################################################
init_linkedlist:
la  $t1, next3_0_1   #$t1 now have the cur->next
la  $t2, ptr3_0_2    #$t2 now have next node
sw  $t2, 0($t1)      #cur->next = next_node
la  $t3, ptr3_0_1     #$t3 now have cur_ptr
la  $t4, int3_0_1     #$t4 have &int4
sw  $t4, 0($t3)       #*(cur_ptr) = &int4

la  $t1, next3_0_2
la  $t2, ptr3_0_3
sw  $t2, 0($t1)
la  $t3, ptr3_0_2     #$t3 now have cur_ptr
la  $t4, int3_0_2     #$t4 have &int4
sw  $t4, 0($t3)       #*(cur_ptr) = &int4

la  $t3, ptr3_0_3     #$t3 now have cur_ptr
la  $t4, int3_0_3     #$t4 have &int4
sw  $t4, 0($t3)       #*(cur_ptr) = &int43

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
while:
beq $t0, $0, end
lw      $t1, 0($t0)         #$t2 have node->data
lw      $a0, 0($t1)         #$t2 have *(node->data)
jal     print_int_and_space
lw      $t0, 4($t0)         #$t1 have node->next
j       while
end:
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
    jal     set_saved_registers  #places data in the $s registers for evil case

    # init linkedlist
    jal     init_linkedlist
    # Code for calling test case goes here

    la      $a0, ptr3_0_1
    la      $a1, int3_1
    lw      $a1, 0($a1)
    jal     increment   # calls the student's code
    # Print result to the terminal and compare with "correct" from server.py
    la      $a0, ptr3_0_1
    jal     print_linkedlist
    jal     print_newline

    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    jal     check_saved_registers  # checks whether $s registers are correct
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
