# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2
test0:	.word	p0x55caa7eeeeb0	p0x55caa7eef050	p0x55caa7eeee90
p0x55caa7eeee90:	.word	61
p0x55caa7eeeeb0:	.word	p0x55caa7eeeef0	p0x55caa7eeefb0	p0x55caa7eeeed0
p0x55caa7eeeed0:	.word	30
p0x55caa7eeeef0:	.word	p0x55caa7eeef30	p0x55caa7eeef70	p0x55caa7eeef10
p0x55caa7eeef10:	.word	93
p0x55caa7eeef30:	.word	0	0	p0x55caa7eeef50
p0x55caa7eeef50:	.word	11
p0x55caa7eeef70:	.word	0	0	p0x55caa7eeef90
p0x55caa7eeef90:	.word	63
p0x55caa7eeefb0:	.word	p0x55caa7eeeff0	p0x55caa7eef010	p0x55caa7eeefd0
p0x55caa7eeefd0:	.word	72
p0x55caa7eeeff0:	.word	0	0	0
p0x55caa7eef010:	.word	0	0	p0x55caa7eef030
p0x55caa7eef030:	.word	60
p0x55caa7eef050:	.word	p0x55caa7eef090	p0x55caa7eef130	p0x55caa7eef070
p0x55caa7eef070:	.word	80
p0x55caa7eef090:	.word	p0x55caa7eef0d0	p0x55caa7eef0f0	p0x55caa7eef0b0
p0x55caa7eef0b0:	.word	64
p0x55caa7eef0d0:	.word	0	0	0
p0x55caa7eef0f0:	.word	0	0	p0x55caa7eef110
p0x55caa7eef110:	.word	73
p0x55caa7eef130:	.word	p0x55caa7eef170	p0x55caa7eef1b0	p0x55caa7eef150
p0x55caa7eef150:	.word	60
p0x55caa7eef170:	.word	0	0	p0x55caa7eef190
p0x55caa7eef190:	.word	61
p0x55caa7eef1b0:	.word	0	0	p0x55caa7eef1d0
p0x55caa7eef1d0:	.word	67
.align 2
test1:	.word	p0x55caa7ef0240	p0x55caa7ef0280	p0x55caa7ef0220
p0x55caa7ef0220:	.word	31
p0x55caa7ef0240:	.word	0	0	p0x55caa7ef0260
p0x55caa7ef0260:	.word	91
p0x55caa7ef0280:	.word	0	0	p0x55caa7ef02a0
p0x55caa7ef02a0:	.word	97
.align 2
test2:	.word	p0x55caa7ef0300	p0x55caa7ef0320	p0x55caa7ef02e0
p0x55caa7ef02e0:	.word	17
p0x55caa7ef0300:	.word	0	0	0
p0x55caa7ef0320:	.word	0	0	0
.align 2
test3:	.word	p0x55caa7ef0380	p0x55caa7ef03a0	p0x55caa7ef0360
p0x55caa7ef0360:	.word	40
p0x55caa7ef0380:	.word	0	0	0
p0x55caa7ef03a0:	.word	0	0	p0x55caa7ef03c0
p0x55caa7ef03c0:	.word	8
.align 2
test4:	.word	p0x55caa7ef0400	p0x55caa7ef0440	0
p0x55caa7ef0400:	.word	0	0	p0x55caa7ef0420
p0x55caa7ef0420:	.word	56
p0x55caa7ef0440:	.word	0	0	p0x55caa7ef0460
p0x55caa7ef0460:	.word	75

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


# main function ########################################################
#
#  this will test 'total_tree'
#
#########################################################################
.globl main
main:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr

    jal     set_saved_registers
    la      $a0, test3
    jal     total_tree
    move    $a0, $v0
    jal     print_int_and_space
    jal     print_newline
    jal     fix_stack
    jal     check_saved_registers

    #jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra