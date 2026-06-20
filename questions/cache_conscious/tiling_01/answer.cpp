#include "definitions.h"

int min(int, int);

void optimizeMe() {
    int TILE_SIZE = 250;
    for (int j = 0; j < N; j += TILE_SIZE) {
        for (int i = 0; i < N; i+=10) {
            for (int jj = j; jj < min(j + TILE_SIZE, N); jj += 10) {
                accum += A[i] * B[jj];
            }
        }
    }
}