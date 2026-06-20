#include "definitions.h"

void builtin_prefetch(const void *addr);

void productSum() {
    for (int i = 0; i < N; i++) {
        builtin_prefetch(&A[i + 16]);
        builtin_prefetch(&B[i + 16]);
        builtin_prefetch(&C[i + 16]);
        result += A[i] * B[i] + C[i];
    }
}