#include "definitions.h"
int min(int, int);

void optimize_me() {
    int TILE_SIZE = 4000;
    
    for (int i = 0; i < N; i += TILE_SIZE) {
        for (int j = 0; j < N; j += TILE_SIZE) {
            for (int ii = i; ii < min(N, i + TILE_SIZE); ii += 20) {
                for (int jj = j; jj < min(N, j + TILE_SIZE); jj += 20) {
                    total_sum += A[ii] * B[jj];
                }
            }
        }
    }
}
