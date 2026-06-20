# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2
test0:	.word	p0x5591d05bdea0	p0x5591d05bded0	p0x5591d05bdf00	p0x5591d05bdf30	56
p0x5591d05bdea0:	.word	0	0	0	0	73
p0x5591d05bded0:	.word	0	0	0	0	30
p0x5591d05bdf00:	.word	0	0	0	0	64
p0x5591d05bdf30:	.word	0	0	0	0	19
.align 2
test1:	.word	p0x5591d05befa0	p0x5591d05bf090	p0x5591d05bf180	p0x5591d05bf270	17
p0x5591d05befa0:	.word	p0x5591d05befd0	p0x5591d05bf000	p0x5591d05bf030	p0x5591d05bf060	26
p0x5591d05befd0:	.word	0	0	0	0	80
p0x5591d05bf000:	.word	0	0	0	0	72
p0x5591d05bf030:	.word	0	0	0	0	56
p0x5591d05bf060:	.word	0	0	0	0	75
p0x5591d05bf090:	.word	p0x5591d05bf0c0	p0x5591d05bf0f0	p0x5591d05bf120	p0x5591d05bf150	30
p0x5591d05bf0c0:	.word	0	0	0	0	31
p0x5591d05bf0f0:	.word	0	0	0	0	16
p0x5591d05bf120:	.word	0	0	0	0	12
p0x5591d05bf150:	.word	0	0	0	0	50
p0x5591d05bf180:	.word	p0x5591d05bf1b0	p0x5591d05bf1e0	p0x5591d05bf210	p0x5591d05bf240	9
p0x5591d05bf1b0:	.word	0	0	0	0	98
p0x5591d05bf1e0:	.word	0	0	0	0	10
p0x5591d05bf210:	.word	0	0	0	0	16
p0x5591d05bf240:	.word	0	0	0	0	86
p0x5591d05bf270:	.word	p0x5591d05bf2a0	p0x5591d05bf2d0	p0x5591d05bf300	p0x5591d05bf330	77
p0x5591d05bf2a0:	.word	0	0	0	0	59
p0x5591d05bf2d0:	.word	0	0	0	0	79
p0x5591d05bf300:	.word	0	0	0	0	49
p0x5591d05bf330:	.word	0	0	0	0	63
.align 2
test2:	.word	p0x5591d05bf390	p0x5591d05bf780	p0x5591d05bfb70	p0x5591d05bff60	56
p0x5591d05bf390:	.word	p0x5591d05bf3c0	p0x5591d05bf4b0	p0x5591d05bf5a0	p0x5591d05bf690	25
p0x5591d05bf3c0:	.word	p0x5591d05bf3f0	p0x5591d05bf420	p0x5591d05bf450	p0x5591d05bf480	38
p0x5591d05bf3f0:	.word	0	0	0	0	1
p0x5591d05bf420:	.word	0	0	0	0	55
p0x5591d05bf450:	.word	0	0	0	0	31
p0x5591d05bf480:	.word	0	0	0	0	48
p0x5591d05bf4b0:	.word	p0x5591d05bf4e0	p0x5591d05bf510	p0x5591d05bf540	p0x5591d05bf570	70
p0x5591d05bf4e0:	.word	0	0	0	0	62
p0x5591d05bf510:	.word	0	0	0	0	77
p0x5591d05bf540:	.word	0	0	0	0	11
p0x5591d05bf570:	.word	0	0	0	0	69
p0x5591d05bf5a0:	.word	p0x5591d05bf5d0	p0x5591d05bf600	p0x5591d05bf630	p0x5591d05bf660	55
p0x5591d05bf5d0:	.word	0	0	0	0	48
p0x5591d05bf600:	.word	0	0	0	0	2
p0x5591d05bf630:	.word	0	0	0	0	84
p0x5591d05bf660:	.word	0	0	0	0	32
p0x5591d05bf690:	.word	p0x5591d05bf6c0	p0x5591d05bf6f0	p0x5591d05bf720	p0x5591d05bf750	92
p0x5591d05bf6c0:	.word	0	0	0	0	52
p0x5591d05bf6f0:	.word	0	0	0	0	1
p0x5591d05bf720:	.word	0	0	0	0	61
p0x5591d05bf750:	.word	0	0	0	0	76
p0x5591d05bf780:	.word	p0x5591d05bf7b0	p0x5591d05bf8a0	p0x5591d05bf990	p0x5591d05bfa80	1
p0x5591d05bf7b0:	.word	p0x5591d05bf7e0	p0x5591d05bf810	p0x5591d05bf840	p0x5591d05bf870	71
p0x5591d05bf7e0:	.word	0	0	0	0	24
p0x5591d05bf810:	.word	0	0	0	0	91
p0x5591d05bf840:	.word	0	0	0	0	50
p0x5591d05bf870:	.word	0	0	0	0	9
p0x5591d05bf8a0:	.word	p0x5591d05bf8d0	p0x5591d05bf900	p0x5591d05bf930	p0x5591d05bf960	8
p0x5591d05bf8d0:	.word	0	0	0	0	77
p0x5591d05bf900:	.word	0	0	0	0	18
p0x5591d05bf930:	.word	0	0	0	0	66
p0x5591d05bf960:	.word	0	0	0	0	83
p0x5591d05bf990:	.word	p0x5591d05bf9c0	p0x5591d05bf9f0	p0x5591d05bfa20	p0x5591d05bfa50	7
p0x5591d05bf9c0:	.word	0	0	0	0	27
p0x5591d05bf9f0:	.word	0	0	0	0	25
p0x5591d05bfa20:	.word	0	0	0	0	77
p0x5591d05bfa50:	.word	0	0	0	0	45
p0x5591d05bfa80:	.word	p0x5591d05bfab0	p0x5591d05bfae0	p0x5591d05bfb10	p0x5591d05bfb40	69
p0x5591d05bfab0:	.word	0	0	0	0	60
p0x5591d05bfae0:	.word	0	0	0	0	56
p0x5591d05bfb10:	.word	0	0	0	0	43
p0x5591d05bfb40:	.word	0	0	0	0	90
p0x5591d05bfb70:	.word	p0x5591d05bfba0	p0x5591d05bfc90	p0x5591d05bfd80	p0x5591d05bfe70	34
p0x5591d05bfba0:	.word	p0x5591d05bfbd0	p0x5591d05bfc00	p0x5591d05bfc30	p0x5591d05bfc60	62
p0x5591d05bfbd0:	.word	0	0	0	0	58
p0x5591d05bfc00:	.word	0	0	0	0	0
p0x5591d05bfc30:	.word	0	0	0	0	29
p0x5591d05bfc60:	.word	0	0	0	0	4
p0x5591d05bfc90:	.word	p0x5591d05bfcc0	p0x5591d05bfcf0	p0x5591d05bfd20	p0x5591d05bfd50	77
p0x5591d05bfcc0:	.word	0	0	0	0	61
p0x5591d05bfcf0:	.word	0	0	0	0	76
p0x5591d05bfd20:	.word	0	0	0	0	85
p0x5591d05bfd50:	.word	0	0	0	0	47
p0x5591d05bfd80:	.word	p0x5591d05bfdb0	p0x5591d05bfde0	p0x5591d05bfe10	p0x5591d05bfe40	11
p0x5591d05bfdb0:	.word	0	0	0	0	19
p0x5591d05bfde0:	.word	0	0	0	0	58
p0x5591d05bfe10:	.word	0	0	0	0	93
p0x5591d05bfe40:	.word	0	0	0	0	45
p0x5591d05bfe70:	.word	p0x5591d05bfea0	p0x5591d05bfed0	p0x5591d05bff00	p0x5591d05bff30	69
p0x5591d05bfea0:	.word	0	0	0	0	96
p0x5591d05bfed0:	.word	0	0	0	0	31
p0x5591d05bff00:	.word	0	0	0	0	27
p0x5591d05bff30:	.word	0	0	0	0	94
p0x5591d05bff60:	.word	p0x5591d05bff90	p0x5591d05c0080	p0x5591d05c0170	p0x5591d05c0260	12
p0x5591d05bff90:	.word	p0x5591d05bffc0	p0x5591d05bfff0	p0x5591d05c0020	p0x5591d05c0050	82
p0x5591d05bffc0:	.word	0	0	0	0	87
p0x5591d05bfff0:	.word	0	0	0	0	14
p0x5591d05c0020:	.word	0	0	0	0	32
p0x5591d05c0050:	.word	0	0	0	0	37
p0x5591d05c0080:	.word	p0x5591d05c00b0	p0x5591d05c00e0	p0x5591d05c0110	p0x5591d05c0140	90
p0x5591d05c00b0:	.word	0	0	0	0	43
p0x5591d05c00e0:	.word	0	0	0	0	13
p0x5591d05c0110:	.word	0	0	0	0	21
p0x5591d05c0140:	.word	0	0	0	0	78
p0x5591d05c0170:	.word	p0x5591d05c01a0	p0x5591d05c01d0	p0x5591d05c0200	p0x5591d05c0230	32
p0x5591d05c01a0:	.word	0	0	0	0	77
p0x5591d05c01d0:	.word	0	0	0	0	11
p0x5591d05c0200:	.word	0	0	0	0	69
p0x5591d05c0230:	.word	0	0	0	0	7
p0x5591d05c0260:	.word	p0x5591d05c0290	p0x5591d05c02c0	p0x5591d05c02f0	p0x5591d05c0320	50
p0x5591d05c0290:	.word	0	0	0	0	50
p0x5591d05c02c0:	.word	0	0	0	0	8
p0x5591d05c02f0:	.word	0	0	0	0	24
p0x5591d05c0320:	.word	0	0	0	0	45
.align 2
test3:	.word	p0x5591d05c0380	p0x5591d05c03b0	p0x5591d05c03e0	p0x5591d05c0410	77
p0x5591d05c0380:	.word	0	0	0	0	1
p0x5591d05c03b0:	.word	0	0	0	0	92
p0x5591d05c03e0:	.word	0	0	0	0	56
p0x5591d05c0410:	.word	0	0	0	0	32
.align 2
test4:	.word	p0x5591d05c0470	p0x5591d05c0560	p0x5591d05c0650	p0x5591d05c0740	31
p0x5591d05c0470:	.word	p0x5591d05c04a0	p0x5591d05c04d0	p0x5591d05c0500	p0x5591d05c0530	79
p0x5591d05c04a0:	.word	0	0	0	0	18
p0x5591d05c04d0:	.word	0	0	0	0	97
p0x5591d05c0500:	.word	0	0	0	0	99
p0x5591d05c0530:	.word	0	0	0	0	97
p0x5591d05c0560:	.word	p0x5591d05c0590	p0x5591d05c05c0	p0x5591d05c05f0	p0x5591d05c0620	93
p0x5591d05c0590:	.word	0	0	0	0	18
p0x5591d05c05c0:	.word	0	0	0	0	23
p0x5591d05c05f0:	.word	0	0	0	0	97
p0x5591d05c0620:	.word	0	0	0	0	24
p0x5591d05c0650:	.word	p0x5591d05c0680	p0x5591d05c06b0	p0x5591d05c06e0	p0x5591d05c0710	18
p0x5591d05c0680:	.word	0	0	0	0	13
p0x5591d05c06b0:	.word	0	0	0	0	20
p0x5591d05c06e0:	.word	0	0	0	0	74
p0x5591d05c0710:	.word	0	0	0	0	92
p0x5591d05c0740:	.word	p0x5591d05c0770	p0x5591d05c07a0	p0x5591d05c07d0	p0x5591d05c0800	97
p0x5591d05c0770:	.word	0	0	0	0	17
p0x5591d05c07a0:	.word	0	0	0	0	30
p0x5591d05c07d0:	.word	0	0	0	0	53
p0x5591d05c0800:	.word	0	0	0	0	52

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
#  this will test 'find_maximum_node'
#
#########################################################################
.globl main
main:
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr

    jal     set_saved_registers
    la      $a0, test4
    jal     find_maximum_node
    lw      $a0, 16($v0)
    jal     print_int_and_space
    jal     print_newline
    jal     fix_stack
    jal     check_saved_registers

    #jal     fix_stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra