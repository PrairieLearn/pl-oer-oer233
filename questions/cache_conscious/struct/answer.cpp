#include "definitions.h"
void builtin_prefetch(const void *addr);
void optimizeMe() {
    for (int i = 0; i < M; i++) {
        total_drills[i] = 0;
    }

    for (int j = 0; j < P; j++) {
        builtin_prefetch(&(drill_sitesAnswer[j+1].drills[0]));
        builtin_prefetch(&(drill_sitesAnswer[j+1].drills[8]));
        builtin_prefetch(&(drill_sitesAnswer[j+1].drills[15]));

        for (int i = 0; i < M; i++) {
            total_drills[i] += drill_sites[j].drills[i];
        }
    }
}
