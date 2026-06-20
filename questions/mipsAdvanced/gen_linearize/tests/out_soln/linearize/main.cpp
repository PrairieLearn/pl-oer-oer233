// compile with g++ -Wall -O0 main.cpp -o linearize
// and run with ./linearize

#include <cstdlib>
#include <stdio.h>

struct node_t {
    node_t *next;
    int data[4];
};
node_t *create_int_quad_list(int seed, int length) {
    if (length == 0) {
        return NULL;
    }
    srand(seed);

    node_t *head = new node_t;
    head->data[0] = rand() % 100;
    head->data[1] = rand() % 100;
    head->data[2] = rand() % 100;
    head->data[3] = rand() % 100;

    head->next = create_int_quad_list(seed + 1, length - 1);

    return head;
}
void print_int_array(int *arr, int length) {
    for (int i = 0; i < length; i++) {
        printf("%d ", arr[i]);
    }
}


int *linearize(node_t *node, int *array) {
   if (node == NULL) {
       return NULL;
   }

   for (int i = 0; i < 4; i++) {
       *array = node->data[i];
       array++;
   }

   return linearize(node->next, array);
}
int main() {
    node_t *test0 = create_int_quad_list(586, 3);
    int *test0_array = new int[12];
    int *test0_after = linearize(test0, test0_array);
    printf("%d ", test0_after - test0_array == 0 ? 1 : 0);
    print_int_array(test0_array, 12);
    printf("\n");
    node_t *test1 = create_int_quad_list(223, 4);
    int *test1_array = new int[16];
    int *test1_after = linearize(test1, test1_array);
    printf("%d ", test1_after - test1_array == 0 ? 1 : 0);
    print_int_array(test1_array, 16);
    printf("\n");
    node_t *test2 = create_int_quad_list(528, 5);
    int *test2_array = new int[20];
    int *test2_after = linearize(test2, test2_array);
    printf("%d ", test2_after - test2_array == 0 ? 1 : 0);
    print_int_array(test2_array, 20);
    printf("\n");
    node_t *test3 = create_int_quad_list(749, 7);
    int *test3_array = new int[28];
    int *test3_after = linearize(test3, test3_array);
    printf("%d ", test3_after - test3_array == 0 ? 1 : 0);
    print_int_array(test3_array, 28);
    printf("\n");
    node_t *test4 = create_int_quad_list(647, 2);
    int *test4_array = new int[8];
    int *test4_after = linearize(test4, test4_array);
    printf("%d ", test4_after - test4_array == 0 ? 1 : 0);
    print_int_array(test4_array, 8);
    printf("\n");
    return 0;
}