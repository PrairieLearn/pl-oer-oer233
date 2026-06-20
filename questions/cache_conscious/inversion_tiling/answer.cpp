#include "definitions.h"

void optimizeMe() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            for (int k = 0; k < 10; k++) {
                y[i][j][k] = k * x[i][j];
            }
        }
    }
}
