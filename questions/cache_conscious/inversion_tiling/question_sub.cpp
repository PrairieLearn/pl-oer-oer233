int min(int, int);
#include "definitions.h"

void optimizeMe() {
    for (int k = 0; k < 10; k++) {
        for (int j = 0; j < N; j++) {
            for (int i = 0; i < N; i++) {
                y[i][j][k] = k * x[i][j];
            }
        }
    }
}
