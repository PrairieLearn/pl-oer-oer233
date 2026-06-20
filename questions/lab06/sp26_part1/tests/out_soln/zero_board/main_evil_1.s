# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2
# Test case 1: 16x16 board with garbage values
# Array is 17x17=289 elements to detect out-of-bounds writes
num_rows:   .word 16
num_cols:   .word 16
array_rows: .word 17        # actual array dimensions (larger than num_rows/num_cols)
array_cols: .word 17
print_len:  .word 289       # 17 * 17 = 289 (print entire array to check bounds)

solution:
  .byte  1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17           # row 0 (17 cols)
  .byte  18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34  # row 1
  .byte  35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51  # row 2
  .byte  52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68  # row 3
  .byte  69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85  # row 4
  .byte  86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102  # row 5
  .byte  103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119  # row 6
  .byte  120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136  # row 7
  .byte  137 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153  # row 8
  .byte  154 155 156 157 158 159 160 161 162 163 164 165 166 167 168 169 170  # row 9
  .byte  171 172 173 174 175 176 177 178 179 180 181 182 183 184 185 186 187  # row 10
  .byte  188 189 190 191 192 193 194 195 196 197 198 199 200 201 202 203 204  # row 11
  .byte  205 206 207 208 209 210 211 212 213 214 215 216 217 218 219 220 221  # row 12
  .byte  222 223 224 225 226 227 228 229 230 231 232 233 234 235 236 237 238  # row 13
  .byte  239 240 241 242 243 244 245 246 247 248 249 250 251 252 253 254 255  # row 14
  .byte  1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17           # row 15
  .byte  18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34  # row 16 (extra row)

.align 2
stack_ptr:  .word 0
saved_good: .asciiz "yes-saved\n"
saved_bad:  .asciiz "no-saved\n"
stack_good: .asciiz "yes-stack\n"
stack_bad:  .asciiz "no-stack\n"


.text
    nop     #START main.s
    nop

# print int and space ##################################################
#
# argument $a0: number to print
# returns       nothing
print_int_and_space:
    li      $v0, PRINT_INT  # load the syscall option for printing ints
    syscall                 # print the number

    li      $a0, ' '        # print a blank space
    li      $v0, PRINT_CHAR # load the syscall option for printing chars
    syscall                 # print the char

    jr      $ra             # return to the calling procedure


# print char array ######################################################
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
    add     $t0, $s2, $s0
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

# print newline ########################################################
#
# no arguments
# returns       nothing
print_newline:
    li      $a0, '\n'       # print a newline char.
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra


#
# Functions for checking callee-save and the stack.
#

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
#  this will test 'zero_board'
#
########################################################################
.globl main
main:
    # allocate stack frame
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    jal     set_saved_registers  # places data in the $s registers for evil case

    # Code for calling test case goes here
    # Call zero_board(num_rows, num_cols, solution)
    lw      $a0, num_rows   # load num_rows from memory
    lw      $a1, num_cols   # load num_cols from memory
    la      $a2, solution   # solution pointer
    jal     zero_board      # calls the student's code

    # Print result to the terminal and compare with "correct" from server.py
    # Print entire 17x17 array to verify out-of-bounds elements unchanged
    la      $a0, solution   # pointer to board
    lw      $a1, print_len  # length = 17 * 17 = 289
    jal     print_char_array
    jal     print_newline

    jal     fix_stack              # in case student destroyed the stack pointer
    jal     check_saved_registers  # checks whether $s registers are correct

    # Clean up the stack
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra

