#include "definitions.h"

int min(int, int);

void transpose() {
    int TILE_SIZE = 64;
    for (int j = 0; j < N; j += TILE_SIZE) {
        for (int i = 0; i < N; i++) {
            for (int jj = j; jj < min(N, j + TILE_SIZE); jj++) {
                B[i][jj] = A[jj][i];
            }
        }
    }
}
