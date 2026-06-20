# word test
# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

# Place data for test case here
# Do not touch anything else until the main function
.data
.align 2
.globl green
green:    .byte 22 15 15 15
.align 2
.globl red
red:      .byte 95 15 15 15
.align 2
.globl blue
blue:     .byte 42 15 15 15

# Test case 0
.align 2
.globl color0
color0:     .word 16512
# Test case 1
.align 2
.globl color1
color1:     .word 1052672

.align 2
swerror: .asciiz "Looks like you overwrote some memory locations you weren't supposed to. Did you remember to check whether you were using bytes or words correctly?"

.align 2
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

# Print result to the terminal and compare with "correct" from server.py
#
# no arguments
# returns nothing
print_result:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)

    li      $t0, 0  # flag for error
    li      $t1, 15 # see if all values are still 15
    la      $a0, red
    lb      $t2, 1($a0)
    beq     $t1, $t2, skip_if0
    li      $t0, 1
skip_if0:
    lb      $t2, 2($a0)
    beq     $t1, $t2, skip_if1
    li      $t0, 1
skip_if1:
    lb      $t2, 3($a0)
    beq     $t1, $t2, skip_if2
    li      $t0, 1
skip_if2:
    lbu     $a0, 0($a0)
    jal     print_int_and_space

    la      $a0, green
    lb      $t2, 1($a0)
    beq     $t1, $t2, skip_if3
    li      $t0, 1
skip_if3:
    lb      $t2, 2($a0)
    beq     $t1, $t2, skip_if4
    li      $t0, 1
skip_if4:
    lb      $t2, 3($a0)
    beq     $t1, $t2, skip_if5
    li      $t0, 1
skip_if5:
    lbu     $a0, 0($a0)
    jal     print_int_and_space

    la      $a0, blue
    lb      $t2, 1($a0)
    beq     $t1, $t2, skip_if6
    li      $t0, 1
skip_if6:
    lb      $t2, 2($a0)
    beq     $t1, $t2, skip_if7
    li      $t0, 1
skip_if7:
    lb      $t2, 3($a0)
    beq     $t1, $t2, skip_if8
    li      $t0, 1
skip_if8:
    lbu     $a0, 0($a0)
    jal     print_int_and_space

    beq     $t0, $0, no_error
    la      $a0, swerror
    jal     print_string_and_space
no_error:
    jal     print_newline

    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra

# main function ########################################################
#
#  this will test 'mips_asm
#
#########################################################################
.globl main
main:
    # allocate stack frame
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    # Code for calling test case 0 goes here
    la      $a0, color0
    la      $a1, red
    la      $a2, green
    la      $a3, blue
    jal     mips_asm  # calls the student's code
    jal     print_result

    # Code for calling test case 1 goes here
    la      $a0, color1
    la      $a1, red
    la      $a2, green
    la      $a3, blue
    jal     mips_asm  # calls the student's code
    jal     print_result

    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra
