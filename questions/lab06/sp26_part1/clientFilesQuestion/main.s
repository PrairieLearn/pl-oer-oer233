# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
.align 2
# Test data defined in student's code
# (num_rows, num_cols, solution are defined in student's code)

.align 2
stack_ptr:  .word 0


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

# print board as matrix #################################################
#
# argument $a0: board array pointer
# argument $a1: num_rows
# argument $a2: num_cols
# returns       nothing
print_board_matrix:
    sub     $sp, $sp, 24
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)     # board pointer
    sw      $s1, 8($sp)     # num_rows
    sw      $s2, 12($sp)    # num_cols
    sw      $s3, 16($sp)    # current row
    sw      $s4, 20($sp)    # current col

    move    $s0, $a0
    move    $s1, $a1
    move    $s2, $a2
    li      $s3, 0          # row = 0

pbm_row_loop:
    bge     $s3, $s1, pbm_done  # if row >= num_rows, done
    li      $s4, 0              # col = 0

pbm_col_loop:
    bge     $s4, $s2, pbm_row_end  # if col >= num_cols, end row

    # Calculate index: row * num_cols + col
    mul     $t0, $s3, $s2       # t0 = row * num_cols
    add     $t0, $t0, $s4       # t0 = row * num_cols + col
    add     $t1, $s0, $t0       # t1 = &board[index]
    lbu     $a0, 0($t1)         # load byte
    jal     print_int_and_space

    addi    $s4, $s4, 1         # col++
    j       pbm_col_loop

pbm_row_end:
    jal     print_newline       # newline after each row
    addi    $s3, $s3, 1         # row++
    j       pbm_row_loop

pbm_done:
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    lw      $s2, 12($sp)
    lw      $s3, 16($sp)
    lw      $s4, 20($sp)
    add     $sp, $sp, 24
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

# fix stack ############################################################
#
# no arguments
# returns       nothing
fix_stack:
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

    # Call zero_board(num_rows, num_cols, solution)
    lw      $a0, num_rows   # load num_rows from memory
    lw      $a1, num_cols   # load num_cols from memory
    la      $a2, solution # solution pointer
    jal     zero_board      # calls the student's code

    # Print result as matrix (for student readability)
    la      $a0, solution   # pointer to board
    lw      $a1, num_rows   # num_rows
    lw      $a2, num_cols   # num_cols
    jal     print_board_matrix

    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra

