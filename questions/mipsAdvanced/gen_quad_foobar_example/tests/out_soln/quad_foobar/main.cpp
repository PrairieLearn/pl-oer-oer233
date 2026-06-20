// compile with g++ -Wall -O0 main.cpp -o quad_foobar
// and run with ./quad_foobar

#include <cstdlib>
#include <stdio.h>

struct node_t {
    node_t *children[4];
    int *data;
};
node_t *create_int_ptr_quad_tree(int seed, int depth) {
    if (depth == 0) {
        return NULL;
    }

    srand(seed);

    node_t *root = new node_t;
    int null_data = rand() % 5;
    if (null_data == 0) {
        root->data = NULL;
    } else {
        root->data = new int(rand() % 100);
    }

    int delta = rand() % 100;

    for (int i = 0; i < 4; i++) {
        root->children[i] = create_int_ptr_quad_tree(seed + delta + i, depth - 1);
    }

    return root;
}



int quad_foobar(node_t *root) {
    if (root == NULL) {
        return 0;
    }

    int foobar = 0;
    if (root->data != NULL) {
        foobar += *(root->data);
    }

    for (int i = 0; i < 4; i++) {
        if ((i & 1) == 0) {
            foobar += quad_foobar(root->children[i]);
        } else {
            foobar -= quad_foobar(root->children[i]);
        }
    }

    return foobar;
}
int main() {
    node_t *test0 = create_int_ptr_quad_tree(374, 3);
    printf("%d \n", quad_foobar(test0));
    node_t *test1 = create_int_ptr_quad_tree(1, 2);
    printf("%d \n", quad_foobar(test1));
    node_t *test2 = create_int_ptr_quad_tree(738, 2);
    printf("%d \n", quad_foobar(test2));
    node_t *test3 = create_int_ptr_quad_tree(563, 2);
    printf("%d \n", quad_foobar(test3));
    node_t *test4 = create_int_ptr_quad_tree(532, 4);
    printf("%d \n", quad_foobar(test4));
    return 0;
}