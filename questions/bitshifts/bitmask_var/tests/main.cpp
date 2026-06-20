#include <stdio.h>      /* printf, NULL */
#include <stdint.h>
#include <stdlib.h>

uint32_t mask_me(uint32_t z, uint32_t position);

int main(int argc, char* argv[]) {
    uint32_t z = strtoul(argv[1], NULL, 10);
    uint32_t position = strtoul(argv[2], NULL, 10);
    printf("%u", mask_me(z, position));
}
