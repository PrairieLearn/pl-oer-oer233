float MIN(float, float);

#define NUM_PRESENTS 12000
#define NUM_STORES 7

struct item {
    float best_price;
    float prices[NUM_STORES];
};

struct item presents[NUM_PRESENTS];
