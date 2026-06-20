#define SIZE 500000

struct pixel_t {
    int x, y, z;
    int r, g, b;
};

void filter1(pixel_t **image1, pixel_t **image2, int i) {
    image2[i]->x = image1[i - 1]->x + image1[i + 1]->x;
    image2[i]->y = image1[i - 1]->y + image1[i + 1]->y;
    image2[i]->z = image1[i - 1]->z + image1[i + 1]->z;
}

void filter2(pixel_t **image1, pixel_t **image2, int i) {
    image2[i]->r = image1[i - 2]->r + image1[i + 2]->r;
    image2[i]->g = image1[i - 2]->g + image1[i + 2]->g;
    image2[i]->b = image1[i - 2]->b + image1[i + 2]->b;
}

void filter3(pixel_t **image, int i) {
    image[i]->x = image[i]->x + image[i + 5]->x;
    image[i]->y = image[i]->y + image[i + 5]->y;
    image[i]->z = image[i]->z + image[i + 5]->z;
}
