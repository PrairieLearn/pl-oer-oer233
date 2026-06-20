# word test
# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

# Place data for test case here
# Do not touch anything else until the main function
.data

.align 2
array: .word 0 0 0 0 0 0 0

.align 2
first:   .word 22

.align 2
second:   .word 92

.align 2
third:   .word 41

.align 2
fourth:  .word 39

.align 2
fifth:   .word 74

.align 2
sixth:  .word 89

.align 2
seventh:   .word 35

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


# function ########################################################
#
#  this will initialized the linkedlist
#
#########################################################################
init_linkedlist:
la  $t1, next0_0_1   #$t1 now have the cur->next
la  $t2, ptr0_0_2    #$t2 now have next node
sw  $t2, 0($t1)      #cur->next = next_node
la  $t3, ptr0_0_1     #$t3 now have cur_ptr
la  $t4, int0_0_1     #$t4 have &int4
sw  $t4, 0($t3)       #*(cur_ptr) = &int4

la  $t1, next0_0_2
la  $t2, ptr0_0_3
sw  $t2, 0($t1)
la  $t3, ptr0_0_2     #$t3 now have cur_ptr
la  $t4, int0_0_2     #$t4 have &int4
sw  $t4, 0($t3)       #*(cur_ptr) = &int4

la  $t1, next0_0_3
la  $t2, ptr0_0_4
sw  $t2, 0($t1)
la  $t3, ptr0_0_3     #$t3 now have cur_ptr
la  $t4, int0_0_3     #$t4 have &int4
sw  $t4, 0($t3)       #*(cur_ptr) = &int43

la  $t3, ptr0_0_4     #$t3 now have cur_ptr
la  $t4, int0_0_4     #$t4 have &int4
sw  $t4, 0($t3)       #*(cur_ptr) = &int4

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

    la  $t3, array              #$t3 now have arr_ptr
    la  $t4, first              #$t4 have &first
    sw  $t4, 0($t3)             #*(arr_ptr) = &first
    la  $t4, second             #$t4 have &second
    add $t3, $t3, 4
    sw  $t4, 0($t3)           #*(arr_ptr + 1) = &second
    la  $t4, third              #$t4 have &third
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 2) = &third
    la  $t4, fourth              #$t4 have &fourth
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 3) = &fourth
    la  $t4, fifth              #$t4 have &fifth
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 4) = &fifth
    la  $t4, sixth              #$t4 have &sixth
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 4) = &sixthth
    la  $t4, seventh              #$t4 have &seventh
    add $t3, $t3, 4
    sw  $t4, 0($t3)             #*(arr_ptr + 4) = &seventh

    la      $a0, array
    add     $a1, $0, 7
    jal     double   # calls the student's code
    
    # Print result to the terminal and compare with "correct" from server.py
    move      $a0, $v0
    jal     print_int_and_space
    jal     print_newline

    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    jal     check_saved_registers  # checks whether $s registers are correct
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
