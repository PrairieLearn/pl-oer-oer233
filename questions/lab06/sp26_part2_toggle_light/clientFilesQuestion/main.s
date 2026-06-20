# syscall constants
PRINT_INT    = 1
PRINT_CHAR   = 11
PRINT_STRING = 4

.data
.align 2
# Test data defined in student's code (student should define: puzzle0)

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
    li      $v0, PRINT_INT
    syscall

    li      $a0, ' '
    li      $v0, PRINT_CHAR
    syscall

    jr      $ra
    nop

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

    move    $s0, $a0        # base
    move    $s1, $a1        # length
    move    $s2, $zero      # i = 0

pca_loop:
    bge     $s2, $s1, pca_end
    add     $t0, $s2, $s0   # addr = base + i
    lbu     $a0, 0($t0)     # unsigned byte
    jal     print_int_and_space
    nop
    addi    $s2, $s2, 1
    j       pca_loop
    nop

pca_end:
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    lw      $s2, 12($sp)
    addi    $sp, $sp, 16
    jr      $ra
    nop

# print newline ########################################################
#
# no arguments
# returns       nothing
print_newline:
    li      $a0, '\n'
    li      $v0, PRINT_CHAR
    syscall
    jr      $ra
    nop

# print board as matrix #################################################
#
# argument $a0: base address of board (unsigned char*)
# argument $a1: num_rows
# argument $a2: num_cols
# prints: rows lines, each line has num_cols integers separated by space
# returns: nothing
print_board_matrix:
    sub     $sp, $sp, 20
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)     # base
    sw      $s1, 8($sp)     # rows
    sw      $s2, 12($sp)    # cols
    sw      $s3, 16($sp)    # r

    move    $s0, $a0        # base
    move    $s1, $a1        # rows
    move    $s2, $a2        # cols
    move    $s3, $zero      # r = 0

pbm_row_loop:
    bge     $s3, $s1, pbm_end
    nop

    move    $t7, $zero      # c = 0

pbm_col_loop:
    bge     $t7, $s2, pbm_row_done
    nop

    # index = r * cols + c
    mul     $t0, $s3, $s2
    addu    $t0, $t0, $t7
    addu    $t1, $s0, $t0   # addr = base + index
    lbu     $a0, 0($t1)     # value
    jal     print_int_and_space
    nop

    addi    $t7, $t7, 1
    j       pbm_col_loop
    nop

pbm_row_done:
    jal     print_newline
    nop
    addi    $s3, $s3, 1
    j       pbm_row_loop
    nop

pbm_end:
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    lw      $s2, 12($sp)
    lw      $s3, 16($sp)
    addi    $sp, $sp, 20
    jr      $ra
    nop

# fix stack ############################################################
#
# no arguments
# returns       nothing
fix_stack:
    lw      $sp, stack_ptr
    jr      $ra
    nop


# main function ########################################################
#
#  this will test 'toggle_light'
#
########################################################################
.globl main
main:
    # allocate stack frame
    addi    $sp, $sp, -4
    sw      $ra, 0($sp)     # save $ra on stack
    sw      $sp, stack_ptr  # save the stack pointer in case student deletes it

    ####################################################################
    # Test case 0
    # Student must define `puzzle0` in their .data:
    # struct layout:
    #   0: num_rows (word)
    #   4: num_cols (word)
    #   8: num_colors (word)
    #  12: board bytes...
    ####################################################################


    # ---- Call toggle_light(row, col, puzzle, action_num) ----
    # Minimal debugger case: center of 3x3 board, add 1 mod num_colors.
    lw      $a0, row           # row
    lw      $a1, col           # col
    la      $a2, puzzle0       # puzzle pointer
    lw      $a3, action_num    # action_num
    jal     toggle_light
    nop

    # ---- Print AFTER board ONLY, as matrix ----
    la      $t2, puzzle0
    lw      $a1, 0($t2)      # num_rows
    lw      $a2, 4($t2)      # num_cols
    addi    $a0, $t2, 12     # &board[0]
    jal     print_board_matrix
    nop

    # Clean up the stack
    jal     fix_stack
    nop
    lw      $ra, 0($sp)
    addi    $sp, $sp, 4
    jr      $ra
    nop
