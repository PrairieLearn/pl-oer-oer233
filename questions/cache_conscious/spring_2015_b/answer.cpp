#include "definitions.h"
int min (int, int);

void optimize_me() {
    int TILE_SIZE = 128;

    for (int i = 0; i < N; i += TILE_SIZE) {
        for (int j = 0; j < N; j += TILE_SIZE) {
            for (int ii = i; ii < min(N, i + TILE_SIZE); ii++) {
                for (int jj = j; jj < min(N, j + TILE_SIZE); jj++) {
                    B[ii][jj] = A[jj][ii];
                }
            }
        }
    }
}
