#include "filter.h"

static const int DISTANCE = 10;
void filter(pixel_t **image1, pixel_t **image2) {
    filter1(image1, image2, 1);
    for (int i = 2; i < 6; i ++) {
        filter1(image1, image2, i);
        filter2(image1, image2, i);
    }

    for (int i = 6; i < SIZE - 2; i ++) {
        builtin_prefetch(image1[i + DISTANCE]);
        builtin_prefetch(image2[i + DISTANCE]);
        filter1(image1, image2, i);
        filter2(image1, image2, i);
        filter3(image2, i - 5);
    }
    filter1(image1, image2, SIZE - 2);
    filter3(image2, SIZE - 7);
    filter3(image2, SIZE - 6);
}
