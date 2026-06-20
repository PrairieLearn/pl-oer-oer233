#include <stdio.h>
#include "cachesim.h"
#include "filter_definitions.h"

unsigned int CACHE_SIZE;
unsigned int BSIZE;
unsigned int ASSO;
unsigned int PREFETCH_DELAY;

pixel_t ** init_image1();
pixel_t ** restore_image1(pixel_t ** image1);
pixel_t ** init_image2();
pixel_t ** restore_image2(pixel_t ** image2);
bool compare(  pixel_t ** image1, pixel_t ** image2);

void filter_question(pixel_t **image1, pixel_t **image2);
void filter(pixel_t **image1, pixel_t **image2);

CacheSimulator simulator;

int main(int argc, char *argv[]){
    sscanf(argv[1], "%d", &CACHE_SIZE);
    sscanf(argv[2], "%d", &BSIZE);
    sscanf(argv[3], "%d", &ASSO);
    sscanf(argv[4], "%d", &PREFETCH_DELAY);

    printf("{\n");

    // initializations
    pixel_t ** image1 = init_image1();
    pixel_t ** image2 = init_image2();

    // initializing simulator
    auto cache_config = CacheConfig(CACHE_SIZE, BSIZE, ASSO, 64);
    auto cache = Cache(cache_config);
    simulator.initialize(&cache);

    // Code Execution
    filter_question(image1, image2);
    printf("    \"Question\": {\n");
    printf("        \"Accesses\": %lu,\n", simulator.get_accesses());
    printf("        \"Hits\": %lu\n", simulator.get_hits());
    printf("    },\n");
    simulator.reset();

    restore_image2(image2);
    filter(image1, image2);
    printf("    \"Submission\": {\n");
    printf("        \"Accesses\": %lu,\n", simulator.get_accesses());
    printf("        \"Hits\": %lu\n", simulator.get_hits());
    printf("    },\n");

    // Compare Results
    if (!compare(image1, image2)){
       printf("    \"match\": false\n");
    }
    else{
       printf("    \"match\": true\n");
    }
    printf("}\n");

    return 0;
}

void builtin_prefetch(const void *addr, ...){
   simulator.prefetch((unsigned long) addr, PREFETCH_DELAY);
}

void builtin_prefetch(unsigned long addr, ...){
   simulator.prefetch(addr, PREFETCH_DELAY);
}
