#include "filter_definitions.h"
#include <stdlib.h>
#include <time.h>

pixel_t *local_copy_data2;

pixel_t ** init_image1(){
    pixel_t *data1 = (pixel_t *) malloc(SIZE * 10 * sizeof(pixel_t));
    pixel_t **image1 = (pixel_t **) malloc(SIZE * sizeof(pixel_t *));

    bool *used = (bool *) calloc(SIZE * 10, sizeof(bool)); // zero-initialized

    for (int i = 0; i < SIZE; i ++) {
        int ii;
        do {
            ii = random() % (SIZE * 10);
        } while (used[ii]);
        used[ii] = true;
        image1[i] = &data1[ii];
        image1[i]->x = random() % 1024;
        image1[i]->y = random() % 1024;
        image1[i]->z = random() % 1024;
        image1[i]->r = random() % 256;
        image1[i]->g = random() % 256;
        image1[i]->b = random() % 256;
    }

    return image1;
}

pixel_t ** restore_image1(pixel_t ** image1){
    return image1;
}

pixel_t ** init_image2(){
    pixel_t *data2 = (pixel_t *) malloc(SIZE * 10 * sizeof(pixel_t));
    pixel_t **image2 = (pixel_t **) malloc(SIZE * sizeof(pixel_t *));

    bool *used = (bool *) calloc(SIZE * 10, sizeof(bool)); // zero-initialized

    for (int i = 0; i < SIZE; i ++) {
        int ii;
        do {
            ii = random() % (SIZE * 10);
        } while (used[ii]);
        used[ii] = true;
        image2[i] = &data2[ii];
    }

    return image2;
}

pixel_t ** restore_image2(pixel_t ** image2){
    // Values need to be saved for comparison
    local_copy_data2 = (pixel_t *) malloc(SIZE * sizeof(pixel_t));
    for (int i = 0; i < SIZE; i++){
        local_copy_data2[i].x = image2[i]->x;
        local_copy_data2[i].y = image2[i]->y;
        local_copy_data2[i].z = image2[i]->z;
        local_copy_data2[i].r = image2[i]->r;
        local_copy_data2[i].g = image2[i]->g;
        local_copy_data2[i].b = image2[i]->b;
    }
    
    // Need to reset image 2 because students can submit empty file.
    for (int i = 0; i < SIZE; i ++) {
        image2[i]->x = 0;
        image2[i]->y = 0;
        image2[i]->z = 0;
        image2[i]->r = 0;
        image2[i]->g = 0;
        image2[i]->b = 0;
    }
    return image2;
}

bool compare(  pixel_t ** image1, pixel_t ** image2){
    // compare image 2 with local copy
    for (int i = 0; i < SIZE; i++){
        if (local_copy_data2[i].x != image2[i]->x || local_copy_data2[i].y != image2[i]->y ||
            local_copy_data2[i].z != image2[i]->z || local_copy_data2[i].r != image2[i]->r ||
            local_copy_data2[i].g != image2[i]->g || local_copy_data2[i].b != image2[i]->b){
              return false;
        }
    }
    return true;
}

int min(int x, int y){
    if (x < y)
        return x;
    else
        return y;
}
