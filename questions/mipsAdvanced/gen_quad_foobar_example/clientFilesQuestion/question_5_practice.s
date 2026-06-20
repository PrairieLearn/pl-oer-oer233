# run with:
#     QtSpim -file main.s question_5.s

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
