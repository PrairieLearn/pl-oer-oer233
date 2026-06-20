int min(int, int);
void builtin_prefetch(const void *addr);
#include "definitions.h"

void optimizeMe() {
    for (int i = 0; i < M; i++) {
        total_drills[i] = 0;

        for (int j = 0; j < P; j++) {
            total_drills[i] += drill_sites[j].drills[i];
        }
    }
}