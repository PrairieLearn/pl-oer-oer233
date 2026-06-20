#define SIZE 500000

struct pixel_t {
    int x, y, z;
    int r, g, b;
};

void filter1(pixel_t **image1, pixel_t **image2, int i);
void filter2(pixel_t **image1, pixel_t **image2, int i);
void filter3(pixel_t **image, int i);
