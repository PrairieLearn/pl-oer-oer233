# run with:
#     QtSpim -file main.s question_4_soln.s

# void swap_pairs(int *array, int length) {
#     length = length & ~1;
# 
#     for (int i = 0; i < length; i += 2) {
#         int temp = array[i];
#         array[i] = array[i + 1];
#         array[i + 1] = temp;
#     }
# }
.globl swap_pairs
swap_pairs:
    li      $t0, 1
    not     $t0, $t0
    and     $a1, $a1, $t0

    move    $t0, $0
sp_for:
    bge     $t0, $a1, sp_done
    mul     $t1, $t0, 4
    add     $t1, $t1, $a0
    lw      $t2, 0($t1)
    lw      $t3, 4($t1)
    sw      $t2, 4($t1)
    sw      $t3, 0($t1)
    add     $t0, $t0, 2
    j       sp_for

sp_done:
    jr      $ra
