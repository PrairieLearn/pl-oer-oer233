int min(int, int);
#include "definitions.h"

void optimize_me() {
    for (int i = 0; i < N; i += 20) {
        for (int j = 0; j < N; j += 20) {
            total_sum += A[i] * B[j];
        }
    }
}