extern unsigned long presentsQuestionAddressOffset;
void builtin_prefetch(unsigned long addr);
float MIN(float, float);

#define NUM_PRESENTS 12000
#define NUM_STORES 7

struct item {
    float best_price;
    float prices[NUM_STORES];
};

struct item presentsQuestion[NUM_PRESENTS];

float cache_access0(float* x);
float cache_access1(float* x);
float cache_access2(float* x, float y);
float cache_access3(float* x);
float optimize_meQuestion(){
    float total_cost = 0;
    for (int i = 0; i < NUM_STORES; i++) {
        for (int j = 0; j < NUM_PRESENTS; j++) {
            cache_access2(&(presentsQuestion[j].best_price), MIN(cache_access0(&(presentsQuestion[j].prices[i])), cache_access1(&(presentsQuestion[j].best_price))));
        }
    }
    for (int j = 0; j < NUM_PRESENTS; j++) {
        total_cost = total_cost + (cache_access3(&(presentsQuestion[j].best_price)));
    }
    return total_cost;
}























