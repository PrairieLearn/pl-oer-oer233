#include "definitions.h"
void builtin_prefetch(const void *addr);

float optimize_me(){
    float total_cost = 0;

    for (int j = 0; j < NUM_PRESENTS; j++) {
        builtin_prefetch(&presents[j+4]);
        float current_best_price = presents[j].best_price;

        for (int i = 0; i < NUM_STORES; i++) {
            current_best_price =  MIN(presents[j].prices[i], current_best_price);
        }

        presents[j].best_price = current_best_price;
        total_cost += current_best_price;
    }
    return total_cost;
}
