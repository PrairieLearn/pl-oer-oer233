# run with:
#     QtSpim -file main.s question_4.s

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
