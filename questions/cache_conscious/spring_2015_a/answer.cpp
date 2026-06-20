void builtin_prefetch(const void *addr);
#include "definitions.h"

void optimize_me() {
    for (int i = 0; i < NUM_ANT_TYPES; i++) {
        total_ants[i] = 0;
    }

    for (int j = 0; j < NUM_HILLS_RECORDED; j++) {
        for (int i = 0; i < NUM_ANT_TYPES; i++) {
            builtin_prefetch(&(hills[j+1].ant_count[i]));
            total_ants[i] += hills[j].ant_count[i];
        }
    }
}
