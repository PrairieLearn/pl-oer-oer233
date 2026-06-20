extern unsigned long presentsAnswerAddressOffset;
void builtin_prefetch(unsigned long addr);
float MIN(float, float);

#define NUM_PRESENTS 12000
#define NUM_STORES 7

struct item {
    float best_price;
    float prices[NUM_STORES];
};

struct item presentsAnswer[NUM_PRESENTS];

void builtin_prefetch(const void *addr);
float cache_access4(float* x);
float cache_access5(float* x);
float cache_access6(float* x, float y);
float optimize_meAnswer(){
    float total_cost = 0;
    for (int j = 0; j < NUM_PRESENTS; j++) {
        builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&presentsAnswer[j+4])) - presentsAnswerAddressOffset);
        float current_best_price = cache_access4(&(presentsAnswer[j].best_price));
        for (int i = 0; i < NUM_STORES; i++) {
            current_best_price =  MIN(cache_access5(&(presentsAnswer[j].prices[i])), current_best_price);
        }
        cache_access6(&(presentsAnswer[j].best_price), current_best_price);
        total_cost += current_best_price;
    }
    return total_cost;
}




















