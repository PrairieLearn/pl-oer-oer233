int min(int, int);
#include "definitions.h"

void optimize_me() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            double temp = 0.0;

            for (int k = 0; k < N; k++) {
                temp += B[i][0] * A[k][j][i];
            }

            C[i][j] = temp;
        }
    }
}