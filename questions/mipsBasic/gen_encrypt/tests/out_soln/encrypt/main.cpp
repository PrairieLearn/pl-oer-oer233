// compile with g++ -Wall -O0 main.cpp -o encrypt
// and run with ./encrypt

#include <cstdlib>
#include <stdio.h>


char *create_char_array(int seed, int length) {
    srand(seed);

    char *arr = new char[length];
    for (int i = 0; i < length; i++) {
        arr[i] = (char) (rand() % 26 + 97);
    }
    return arr;
}
void print_char_array(char *arr, int length) {
    for (int i = 0; i < length; i++) {
        printf("%d ", (int) arr[i]);
    }
}

void encrypt(char * src, char * dst, char * key, int length) {
   int temp = length + 4 - (length % 4);
   for (int i = 0; i < length; i++) {
      dst[i] = src[i] ^ key[i % 4];
   }
   for (int i = length; i < temp; i++) {
      dst[i] = key[i % 4];
   }
}

int main() {
    char *test0_2 = create_char_array(136, 5);
    char *test0_1 = new char[8]
    char *test0_3 = {1, 50, 51, 51};
    encrypt(test0_1, test0_2, test0_3, 5);
    print_char_array(test0_3, 8);
    printf("\n");
    char *test1_1 = create_char_array(549, 5);
    char *test1_2 = new char[8];
    char *test1_3 = {5, 50, 51, 51};
    encrypt(test1_1, test1_2, test1_3, 5);
    print_char_array(test1_3, 8);
    printf("\n");
    char *test2_1 = create_char_array(903, 15);
    char *test2_2 = new char[15];
    char *test2_3 = {9, 10, 11, 50};
    encrypt(test2_1, test2_2, test2_3, 15);
    print_char_array(test2_3, 16);
    printf("\n");
    char *test3_1 = create_char_array(341, 13);
    char *test3_2 = new char[16];
    char *test3_3 = {13, 50, 51, 51};
    encrypt(test3_1, test3_2, test3_3, 13);
    print_char_array(test3_3, 16);
    printf("\n");
    char *test4_1 = create_char_array(134, 11);
    char *test4_2 = new char[12]
    char *test4_3 = {17, 18, 19, 51};
    encrypt(test4_1, test4_2, test4_3, 11);
    print_char_array(test4_3, 12);
    printf("\n");
    return 0;
}