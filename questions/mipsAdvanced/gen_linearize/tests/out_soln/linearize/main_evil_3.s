# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2
test0_array: .space 48
.align 2
test0:	.word	p0x55e81a007e90	18	85	8	86
p0x55e81a007e90:	.word	p0x55e81a007eb0	31	7	50	64
p0x55e81a007eb0:	.word	0	16	42	47	88
.align 2
test1_array: .space 64
.align 2
test1:	.word	p0x55e81a008f40	15	92	86	21
p0x55e81a008f40:	.word	p0x55e81a008f60	87	82	71	57
p0x55e81a008f60:	.word	p0x55e81a008f80	64	43	32	70
p0x55e81a008f80:	.word	0	91	23	96	64
.align 2
test2_array: .space 80
.align 2
test2:	.word	p0x55e81a009010	51	3	80	90
p0x55e81a009010:	.word	p0x55e81a009030	98	37	14	37
p0x55e81a009030:	.word	p0x55e81a009050	5	87	25	82
p0x55e81a009050:	.word	p0x55e81a009070	80	77	26	9
p0x55e81a009070:	.word	0	32	96	81	8
.align 2
test3_array: .space 112
.align 2
test3:	.word	p0x55e81a009110	24	80	18	59
p0x55e81a009110:	.word	p0x55e81a009130	74	89	42	26
p0x55e81a009130:	.word	p0x55e81a009150	3	29	5	51
p0x55e81a009150:	.word	p0x55e81a009170	62	50	17	61
p0x55e81a009170:	.word	p0x55e81a009190	88	60	6	82
p0x55e81a009190:	.word	p0x55e81a0091b0	5	63	77	1
p0x55e81a0091b0:	.word	0	57	68	56	21
.align 2
test4_array: .space 32
.align 2
test4:	.word	p0x55e81a009270	92	84	67	18
p0x55e81a009270:	.word	0	26	84	12	99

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

# main function ########################################################
#
#  this will test 'linearize'
#
#########################################################################
.globl main
main:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr

    jal     set_saved_registers
    la      $a0, test3
    la      $a1, test3_array
    jal     linearize
    move    $a0, $v0
    jal     print_int_and_space
    la      $a0, test3_array
    li      $a1, 28
    jal     print_int_array
    jal     print_newline
    jal     fix_stack
    jal     check_saved_registers

    #jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra