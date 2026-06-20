#include "simplecache.h"
#include <cstdio>
#include <cstring>

void print_result(int result) {
  if(result == 0xdeadbeef)
    printf("m\n");
  else
    printf("h\n");
}

int main(int argc, char **argv) {
  SimpleCache sc(2, 2);
  char a[4] = {0, 0, 0, 0};

  if(!strcmp(argv[1], "basic")) {
    print_result(sc.find(0, 0, 0));

    sc.insert(0, 0, a);

    print_result(sc.find(0, 0, 0));
    print_result(sc.find(0, 0, 1));
    print_result(sc.find(0, 0, 2));
    print_result(sc.find(0, 0, 3));
    print_result(sc.find(0, 1, 0));
  } else if(!strcmp(argv[1], "associativity")) {
    print_result(sc.find(0, 0, 0));
    print_result(sc.find(1, 0, 0));

    sc.insert(0, 0, a);
    print_result(sc.find(0, 0, 0));
    sc.insert(1, 0, a);
    print_result(sc.find(1, 0, 0));
    print_result(sc.find(0, 0, 0));
  } else if(!strcmp(argv[1], "lru")) {
    print_result(sc.find(0, 0, 0));
    print_result(sc.find(1, 0, 0));
    print_result(sc.find(2, 0, 0));

    sc.insert(0, 0, a);
    print_result(sc.find(0, 0, 0));

    sc.insert(1, 0, a);
    print_result(sc.find(1, 0, 0));
    sc.insert(2, 0, a);
    print_result(sc.find(2, 0, 0));
    print_result(sc.find(1, 0, 0));
    print_result(sc.find(0, 0, 0));
  }

  return 0;
}
