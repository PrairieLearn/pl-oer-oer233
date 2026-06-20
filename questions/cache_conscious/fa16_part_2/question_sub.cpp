int min(int, int);
void builtin_prefetch(const void *addr);
#include "definitions.h"

float optimize_me(){
    float total_cost = 0;

    for (int i = 0; i < NUM_STORES; i++) {
        for (int j = 0; j < NUM_PRESENTS; j++) {
            presents[j].best_price =  MIN(presents[j].prices[i], presents[j].best_price);
        }
    }

    for (int j = 0; j < NUM_PRESENTS; j++) {
        total_cost += presents[j].best_price;
    }

    return total_cost;
}
