#define N 2000

#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>

/* Function declarations */
void transpose();

extern int A[N][N];
extern int B[N][N];
int C[N][N];

void
transpose_none() {
    for (int i = 0; i < N; i ++) {
        for (int j = 0; j < N; j ++) {
            C[i][j] = A[j][i];
        }
    }
}

int
main(int argc, char *argv[]) {
    // allocate memory for the images.
    for (int i = 0; i < N; i ++) {
        for (int j = 0; j < N; j ++) {
            A[i][j] = random() % 10;
            B[i][j] = 0;
            C[i][j] = 0;
        }
    }

    clock_t c0 = clock(), c1;

    transpose_none();

    c1 = clock();
    printf("Elapsed CPU time without optimization is %lf seconds\n",
           (((double) c1) - c0) / CLOCKS_PER_SEC);

    c0 = clock();

    transpose();

    c1 = clock();
    printf("Elapsed CPU time with optimization is %lf seconds\n",
           (((double) c1) - c0) / CLOCKS_PER_SEC);

    // check to make sure we did things right
    bool matches = true;
    for (int i = 0; i < N; i ++) {
        for (int j = 0; j < N; j ++) {
            if (C[i][j] != B[i][j]) {
                matches = false;
                break;
            }
        }
    }
    printf("the transformed images %s\n", matches ? "match" : "don't match");
}

int min(int x, int y){
    if (x < y)
        return x;
    else
        return y;
}
