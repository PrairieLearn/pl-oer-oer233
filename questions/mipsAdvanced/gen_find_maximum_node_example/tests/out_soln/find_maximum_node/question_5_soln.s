# run with:
#     QtSpim -file main.s question_5_soln.s

# struct node_t {
#     node_t *children[4];
#     int data;
# };
# 
# node_t *find_maximum_node(node_t *node) {
#     node_t *max = node;
#     for (int i = 0; i < 4; i++) {
#         if (node->children[i] != NULL) {
#             node_t *max_of_child = find_maximum_node(node->children[i]);
#             if (max_of_child->data > max->data) {
#                 max = max_of_child;
#             }
#         }
#     }
#     return max;
# }
.globl find_maximum_node
find_maximum_node:
    sub     $sp, $sp, 16
    sw      $ra, 0($sp)
    sw      $s0, 4($sp)
    sw      $s1, 8($sp)
    sw      $s2, 12($sp)

    move    $s0, $a0  # node_t *node
    move    $s2, $a0  # node_t *max
    move    $s1, $0   # int i

fmn_for:
    bge     $s1, 4, fmn_done     # i < 4
    mul     $t0, $s1, 4
    add     $t0, $t0, $s0
    lw      $a0, 0($t0)          # node->children[i]
    beq     $a0, $0, fmn_cont    # ... != NULL
    jal     find_maximum_node  # node_t *max_of_child = ...
    lw      $t0, 16($v0)
    lw      $t1, 16($s2)
    ble     $t0, $t1, fmn_cont   # max_of_child->data > max->data
    move    $s2, $v0             # max = max_of_child
fmn_cont:
    add     $s1, $s1, 1          # i++
    j       fmn_for

fmn_done:
    move    $v0, $s2             # return max
    lw      $ra, 0($sp)
    lw      $s0, 4($sp)
    lw      $s1, 8($sp)
    lw      $s2, 12($sp)
    add     $sp, $sp, 16
    jr      $ra
