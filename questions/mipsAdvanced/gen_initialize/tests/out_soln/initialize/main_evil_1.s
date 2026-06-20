# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2
test0:	.word	p0x55b00ceeceb0	p0x55b00ceecef0	p0x55b00ceece90
p0x55b00ceece90:	.word	95
p0x55b00ceeceb0:	.word	0	0	p0x55b00ceeced0
p0x55b00ceeced0:	.word	4
p0x55b00ceecef0:	.word	0	0	0
.align 2
test1:	.word	p0x55b00ceedf60	p0x55b00ceee000	p0x55b00ceedf40
p0x55b00ceedf40:	.word	37
p0x55b00ceedf60:	.word	p0x55b00ceedf80	p0x55b00ceedfc0	0
p0x55b00ceedf80:	.word	0	0	p0x55b00ceedfa0
p0x55b00ceedfa0:	.word	7
p0x55b00ceedfc0:	.word	0	0	p0x55b00ceedfe0
p0x55b00ceedfe0:	.word	30
p0x55b00ceee000:	.word	p0x55b00ceee040	p0x55b00ceee080	p0x55b00ceee020
p0x55b00ceee020:	.word	74
p0x55b00ceee040:	.word	0	0	p0x55b00ceee060
p0x55b00ceee060:	.word	38
p0x55b00ceee080:	.word	0	0	p0x55b00ceee0a0
p0x55b00ceee0a0:	.word	28
.align 2
test2:	.word	p0x55b00ceee100	p0x55b00ceee1c0	p0x55b00ceee0e0
p0x55b00ceee0e0:	.word	13
p0x55b00ceee100:	.word	p0x55b00ceee140	p0x55b00ceee180	p0x55b00ceee120
p0x55b00ceee120:	.word	53
p0x55b00ceee140:	.word	0	0	p0x55b00ceee160
p0x55b00ceee160:	.word	12
p0x55b00ceee180:	.word	0	0	p0x55b00ceee1a0
p0x55b00ceee1a0:	.word	92
p0x55b00ceee1c0:	.word	p0x55b00ceee200	p0x55b00ceee220	p0x55b00ceee1e0
p0x55b00ceee1e0:	.word	45
p0x55b00ceee200:	.word	0	0	0
p0x55b00ceee220:	.word	0	0	p0x55b00ceee240
p0x55b00ceee240:	.word	30
.align 2
test3:	.word	p0x55b00ceee2a0	p0x55b00ceee360	p0x55b00ceee280
p0x55b00ceee280:	.word	95
p0x55b00ceee2a0:	.word	p0x55b00ceee2e0	p0x55b00ceee320	p0x55b00ceee2c0
p0x55b00ceee2c0:	.word	95
p0x55b00ceee2e0:	.word	0	0	p0x55b00ceee300
p0x55b00ceee300:	.word	95
p0x55b00ceee320:	.word	0	0	p0x55b00ceee340
p0x55b00ceee340:	.word	95
p0x55b00ceee360:	.word	p0x55b00ceee3a0	p0x55b00ceee3e0	p0x55b00ceee380
p0x55b00ceee380:	.word	95
p0x55b00ceee3a0:	.word	0	0	p0x55b00ceee3c0
p0x55b00ceee3c0:	.word	95
p0x55b00ceee3e0:	.word	0	0	p0x55b00ceee400
p0x55b00ceee400:	.word	95
.align 2
test4:	.word	p0x55b00ceee460	p0x55b00ceee4a0	p0x55b00ceee440
p0x55b00ceee440:	.word	85
p0x55b00ceee460:	.word	0	0	p0x55b00ceee480
p0x55b00ceee480:	.word	4
p0x55b00ceee4a0:	.word	0	0	p0x55b00ceee4c0
p0x55b00ceee4c0:	.word	37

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

    jal     set_saved_registers
    la      $a0, test1
    li      $a1, 67
    jal     initialize
    la      $a0, test1
    jal     print_int_ptr_binary_tree
    jal     print_newline
    jal     fix_stack
    jal     check_saved_registers

    #jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra