# run with:
#     QtSpim -file main.s question_4_soln.s

# void hailstone(int *array, int length, int n) {
#     for (int i = 0; i < length; i++) {
#         array[i] = n;
#         if (n == 1) {
#             break;
#         }
#         if ((n & 1) == 0) {
#             n = n / 2;
#         } else {
#             n = (3 * n) + 1;
#         }
#     }
# }
.globl hailstone
hailstone:
    li      $t0, 0

h_for:
    bge     $t0, $a1, h_ret

    mul     $t1, $t0, 4
    add     $t1, $t1, $a0
    sw      $a2, 0($t1)

    beq     $a2, 1, h_ret

    and     $t1, $a2, 1
    bne     $t1, 0, h_else
    div     $a2, $a2, 2
    j       h_cont

h_else:
    mul     $a2, $a2, 3
    add     $a2, $a2, 1

h_cont:
    add     $t0, $t0, 1
    j       h_for

h_ret:
    jr      $ra
