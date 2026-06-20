#define N 30000

double AAnswer[N];
double BAnswer[N];

double total_sumAnswer = 0;
int min(int, int);
double cache_access2(double* x);
double cache_access3(double* x);
void optimize_meAnswer() {
    int TILE_SIZE = 4000;
    for (int i = 0; i < N; i += TILE_SIZE) {
        for (int j = 0; j < N; j += TILE_SIZE) {
            for (int ii = i; ii < min(N, i + TILE_SIZE); ii += 20) {
                for (int jj = j; jj < min(N, j + TILE_SIZE); jj += 20) {
                    total_sumAnswer = total_sumAnswer + (cache_access2(&(AAnswer[ii])) * cache_access3(&(BAnswer[jj])));
                }
            }
        }
    }
}




















