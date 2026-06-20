#define N 2000

double AAnswer[N][N];
double BAnswer[N][N];
int min (int, int);
double cache_access2(double* x);
double cache_access3(double* x, double y);
void optimize_meAnswer() {
    int TILE_SIZE = 128;
    for (int i = 0; i < N; i += TILE_SIZE) {
        for (int j = 0; j < N; j += TILE_SIZE) {
            for (int ii = i; ii < min(N, i + TILE_SIZE); ii++) {
                for (int jj = j; jj < min(N, j + TILE_SIZE); jj++) {
                    cache_access3(&(BAnswer[ii][jj]), cache_access2(&(AAnswer[jj][ii])));
                }
            }
        }
    }
}
















