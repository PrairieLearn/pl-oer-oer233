// compile with g++ -Wall -O0 main.cpp -o initialize
// and run with ./initialize

#include <cstdlib>
#include <stdio.h>

struct node_t {
    node_t *left;
    node_t *right;
    int *data;
};
node_t *create_int_ptr_binary_tree(int seed, int depth) {
    if (depth == 0) {
        return NULL;
    }
    srand(seed);

    node_t *root = new node_t;
    int null_data = rand() % 5;
    if (null_data == 0) {
        root->data = NULL;
    } else {
        root->data = new int;
        *(root->data) = rand() % 100;
    }

    int delta = rand() % 100;
    
    root->left = create_int_ptr_binary_tree(seed + delta, depth - 1);
    root->right = create_int_ptr_binary_tree(seed - delta, depth - 1);

    return root;
}
void print_int_ptr_binary_tree(node_t *root) {
    if (root == NULL) {
        return;
    }

    if (root->data != NULL) {
        printf("%d ", *(root->data));
    } else {
        printf("(null) ");
    }
    
    print_int_ptr_binary_tree(root->left);
    print_int_ptr_binary_tree(root->right);
}


void initialize(node_t *root, int value) {
    if (root == NULL) {
        return;
    }

    if (root->data != NULL) {
        *(root->data) = value;
    }

    if (root->left != NULL) {
        initialize(root->left, value);
    }

    if (root->right != NULL) {
        initialize(root->right, value);
    }
}
int main() {
    node_t *test0 = create_int_ptr_binary_tree(761, 2);
    initialize(test0, 50);
    print_int_ptr_binary_tree(test0);
    printf("\n");
    node_t *test1 = create_int_ptr_binary_tree(529, 3);
    initialize(test1, 67);
    print_int_ptr_binary_tree(test1);
    printf("\n");
    node_t *test2 = create_int_ptr_binary_tree(955, 3);
    initialize(test2, 3);
    print_int_ptr_binary_tree(test2);
    printf("\n");
    node_t *test3 = create_int_ptr_binary_tree(706, 3);
    initialize(test3, 98);
    print_int_ptr_binary_tree(test3);
    printf("\n");
    node_t *test4 = create_int_ptr_binary_tree(591, 2);
    initialize(test4, 1);
    print_int_ptr_binary_tree(test4);
    printf("\n");
    return 0;
}