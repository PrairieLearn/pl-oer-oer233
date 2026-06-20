#include "definitions.h"
void builtin_prefetch(const void *addr);

void optimize_me() {
    for (int i = 0; i < N; i++) {
        builtin_prefetch(&A[0][i+32]);
        builtin_prefetch(&B[i+32]);
        B[i] = A[0][i];
    }

    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            builtin_prefetch(&A[i][j+32]);
            builtin_prefetch(&C[i][j+32]);
            A[i][j] = m * C[i][j];
        }
    }

    for (int i = 0; i < N; i++) {
        builtin_prefetch(&B[i+32]);
        builtin_prefetch(&D[i+32]);
        D[i] = B[i] * B[i];
    }
}
