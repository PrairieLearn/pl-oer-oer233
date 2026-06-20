# run with:
#     QtSpim -file main.s question_5_soln.s

# struct node_t {
#     node_t *children[4];
#     int *data;
# };
# 
# int quad_foobar(node_t *root) {
#     if (root == NULL) {
#         return 0;
#     }
# 
#     int foobar = 0;
#     if (root->data != NULL) {
#         foobar += *(root->data);
#     }
# 
#     for (int i = 0; i < 4; i++) {
#         if ((i & 1) == 0) {
#             foobar += quad_foobar(root->children[i]);
#         } else {
#             foobar -= quad_foobar(root->children[i]);
#         }
#     }
# 
#     return foobar;
# }
.globl quad_foobar
quad_foobar:
    bne     $a0, $0, tq_go
    move    $v0, $0
    jr      $ra
tq_go:
    sub     $sp, $sp, 12
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)
    sw      $s1, 8($sp)
    move    $s0, $a0

    move    $s1, $0
    lw      $t0, 16($s0)
    beq     $t0, $0, tq_rec
    lw      $s1, 0($t0)

tq_rec:
    lw      $a0, 0($s0)
    jal     quad_foobar
    add     $s1, $s1, $v0
    lw      $a0, 4($s0)
    jal     quad_foobar
    sub     $s1, $s1, $v0
    lw      $a0, 8($s0)
    jal     quad_foobar
    add     $s1, $s1, $v0
    lw      $a0, 12($s0)
    jal     quad_foobar
    sub     $s1, $s1, $v0

    move    $v0, $s1

    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    add     $sp, $sp, 12
    jr      $ra
