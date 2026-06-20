# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2

null_str: .asciiz "(null) "
.align 2
stack_ptr: .word 0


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


fix_stack:
    lw      $sp, stack_ptr
    jr      $ra

# print int ptr binary tree ########################################################
#
# argument $a0: int ptr binary tree
# argument $a1: is_root
# returns       nothing
print_int_ptr_binary_tree:
    bne     $a0, $0, pipbt_go
    jr      $ra
pipbt_go:
    sub     $sp, $sp, 8
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)
    move    $s0, $a0

    lw      $t0, 8($s0)
    beq     $t0, $0, pipbt_null
    lw      $a0, 0($t0)
    jal     print_int_and_space
    j       pipbt_rec
pipbt_null:
    la      $a0, null_str
    jal     print_string

pipbt_rec:
    lw      $a0, 0($s0)
    jal     print_int_ptr_binary_tree

    lw      $a0, 4($s0)
    jal     print_int_ptr_binary_tree

pipbt_done:
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    add     $sp, $sp, 8
    jr      $ra

# main function ########################################################
#
#  this will test 'initialize'
#
#########################################################################
.globl main
main:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr

    la      $a0, test0_root
    lw      $a1, test0_value
    jal     initialize
    la      $a0, test0_root
    jal     print_int_ptr_binary_tree
    jal     print_newline

    la      $a0, test1_root
    lw      $a1, test1_value
    jal     initialize
    la      $a0, test1_root
    jal     print_int_ptr_binary_tree
    jal     print_newline

    jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra