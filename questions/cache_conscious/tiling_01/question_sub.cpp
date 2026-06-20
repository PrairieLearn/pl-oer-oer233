int min(int, int);
#include "definitions.h"

void optimizeMe() {
    for (int i = 0 ; i < N ; i += 10) {
        for (int j = 0 ; j < N ; j += 10) {
            accum += A[i] * B[j];
        }
    }
}
