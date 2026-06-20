#include "definitions.h"
int min(int, int);

void optimize_me() {
    int TILESIZE = 20;
    for (int i = 0; i < N; i += TILESIZE) {
        for (int j = 0; j < N; j++) {
            for (int ii = i; ii < min(N, (i + TILESIZE)); ii++) {
                C[ii][j] = 0.0;
            }

            for (int k = 0; k < N; k++) {
                for (int ii = i; ii < min(N, (i + TILESIZE)); ii++) {
                    C[ii][j] += B[ii][0] * A[k][j][ii];
                }
            }
        }
    }
}
