#include "definitions.h"
void builtin_prefetch(const void *addr);
void optimize_me() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j += 2) {
            builtin_prefetch(&(A[i][j + 32]));
            A[i][j] = A[i][j+1];
        }
    }

    for (int j = 0; j < N; j += 2) {
        for (int i = 0; i < N; i++) {
            builtin_prefetch(&(B[j+2][i]));
            builtin_prefetch(&(B[j+3][i]));
            B[j][i] = B[j+1][i];
        }
    }
}
