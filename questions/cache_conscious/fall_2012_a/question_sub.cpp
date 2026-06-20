int min(int, int);
void builtin_prefetch(const void *addr);
#include "definitions.h"

void optimize_me() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j += 2) {
            A[i][j] = A[i][j+1];
            B[j][i] = B[j+1][i];
        }
    }
}