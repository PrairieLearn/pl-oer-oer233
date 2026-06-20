#include <stdio.h>      /* printf, NULL */
#include <stdint.h>
#include <stdlib.h>

uint32_t setbit_to_value(uint32_t z, uint32_t position, uint32_t value);

int main(int argc, char* argv[]) {
    uint32_t z = strtoul(argv[1], NULL, 10);
    uint32_t position = strtoul(argv[2], NULL, 10);
    uint32_t value = strtoul(argv[3], NULL, 10);
    printf("%u", setbit_to_value(z, position, value));
}
