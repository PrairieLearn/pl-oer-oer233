# syscall constants
PRINT_INT = 1
PRINT_CHAR = 11
PRINT_STRING = 4

.data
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
    lbu     $a0, 0($t0)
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

# fix stack ############################################################
#
# no arguments
# returns       nothing
fix_stack:
    lw      $sp, stack_ptr
    jr      $ra


# board_done ###########################################################
# bool board_done(int num_rows, int num_cols, unsigned char* board)
# Returns 1 if all cells are 0, else 0
board_done:
    li      $t0, 0          # row = 0
bd_row_loop:
    bge     $t0, $a0, bd_all_zero
    li      $t1, 0          # col = 0
bd_col_loop:
    bge     $t1, $a1, bd_next_row
    mul     $t2, $t0, $a1
    add     $t2, $t2, $t1
    add     $t3, $a2, $t2
    lbu     $t4, 0($t3)
    bne     $t4, $0, bd_found_nonzero
    addi    $t1, $t1, 1
    j       bd_col_loop
bd_next_row:
    addi    $t0, $t0, 1
    j       bd_row_loop
bd_found_nonzero:
    li      $v0, 0
    jr      $ra
bd_all_zero:
    li      $v0, 1
    jr      $ra


# toggle_light #########################################################
# void toggle_light(int row, int col, LightsOuts* puzzle, int action_num)
# $a0 = row, $a1 = col, $a2 = puzzle, $a3 = action_num
toggle_light:
    lw      $t0, 0($a2)     # num_rows
    lw      $t1, 4($a2)     # num_cols
    lw      $t2, 8($a2)     # num_colors
    add     $t3, $a2, 12    # board = puzzle->board

    # board[row*num_cols + col] = (board[row*num_cols + col] + action_num) % num_colors
    mul     $t4, $a0, $t1   # row * num_cols
    add     $t4, $t4, $a1   # row*num_cols + col
    add     $t5, $t3, $t4   # &board[row*num_cols + col]
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)

    # if (row > 0): board[(row-1)*num_cols + col] = ...
    ble     $a0, $0, tl_skip_up
    sub     $t4, $a0, 1     # row - 1
    mul     $t4, $t4, $t1   # (row-1) * num_cols
    add     $t4, $t4, $a1   # (row-1)*num_cols + col
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_up:

    # if (col > 0): board[row*num_cols + col-1] = ...
    ble     $a1, $0, tl_skip_left
    mul     $t4, $a0, $t1   # row * num_cols
    sub     $t7, $a1, 1     # col - 1
    add     $t4, $t4, $t7   # row*num_cols + col - 1
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_left:

    # if (row < num_rows - 1): board[(row+1)*num_cols + col] = ...
    sub     $t7, $t0, 1     # num_rows - 1
    bge     $a0, $t7, tl_skip_down
    add     $t4, $a0, 1     # row + 1
    mul     $t4, $t4, $t1   # (row+1) * num_cols
    add     $t4, $t4, $a1   # (row+1)*num_cols + col
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_down:

    # if (col < num_cols - 1): board[row*num_cols + col+1] = ...
    sub     $t7, $t1, 1     # num_cols - 1
    bge     $a1, $t7, tl_skip_right
    mul     $t4, $a0, $t1   # row * num_cols
    add     $t8, $a1, 1     # col + 1
    add     $t4, $t4, $t8   # row*num_cols + col + 1
    add     $t5, $t3, $t4
    lbu     $t6, 0($t5)
    add     $t6, $t6, $a3
    rem     $t6, $t6, $t2
    sb      $t6, 0($t5)
tl_skip_right:

    jr      $ra


# main function ########################################################
#
#  this will test 'solve'
#
########################################################################
.globl main
main:
    # allocate stack frame
    sub     $sp, $sp, 4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    # Call solve(puzzle, solution, row, col)
    la      $a0, puzzle
    la      $a1, solution
    lw      $a2, row
    lw      $a3, col
    li      $v0, -1
    jal     solve           # calls the student's code

    # Print return value
    move    $a0, $v0
    jal     print_int_and_space

    # Print solution array (num_rows * num_cols elements)
    la      $t0, puzzle
    lw      $t1, 0($t0)     # num_rows
    lw      $t2, 4($t0)     # num_cols
    mul     $a1, $t1, $t2   # length = num_rows * num_cols
    la      $a0, solution
    jal     print_char_array

    jal     print_newline

    # Clean up the stack
    jal     fix_stack      # in case the student destroyed the stack pointer
    lw      $ra, 0($sp)
    add     $sp, $sp, 4
    jr      $ra


