#include "definitions.h"

void optimizeMe() {
    for (int i = 0; i < N - 1; i++) {
        E[i] = A[i] / E[i];
        B[i] = A[i] * A[i];
        C[i] = k * (D[i] + B[i]);
    }

    for (int i = 0; i < N - 1; i++) {
        D[i + 1] = (D[i] + C[i]);
    }
}
