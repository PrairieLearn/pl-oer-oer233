#include "filter_definitions.h"

int cache_write(int* x, int y);
int cache_read(int* x);

void filter1(pixel_t **image1, pixel_t **image2, int i) {
    cache_write(&(image2[i]->x), cache_read(&(image1[i - 1]->x)) + cache_read(&(image1[i + 1]->x)));
    cache_write(&(image2[i]->y), cache_read(&(image1[i - 1]->y)) + cache_read(&(image1[i + 1]->y)));
    cache_write(&(image2[i]->z), cache_read(&(image1[i - 1]->z)) + cache_read(&(image1[i + 1]->z)));
}

void filter2(pixel_t **image1, pixel_t **image2, int i) {
    cache_write(&(image2[i]->r), cache_read(&(image1[i - 2]->r)) + cache_read(&(image1[i + 2]->r)));
    cache_write(&(image2[i]->g), cache_read(&(image1[i - 2]->g)) + cache_read(&(image1[i + 2]->g)));
    cache_write(&(image2[i]->b), cache_read(&(image1[i - 2]->b)) + cache_read(&(image1[i + 2]->b)));
}

void filter3(pixel_t **image, int i) {
    cache_write(&(image[i]->x), cache_read(&(image[i]->x)) + cache_read(&(image[i + 5]->x)));
    cache_write(&(image[i]->y), cache_read(&(image[i]->y)) + cache_read(&(image[i + 5]->y)));
    cache_write(&(image[i]->z), cache_read(&(image[i]->z)) + cache_read(&(image[i + 5]->z)));
}
