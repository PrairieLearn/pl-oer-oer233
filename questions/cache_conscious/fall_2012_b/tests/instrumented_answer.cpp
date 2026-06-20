#define N 100

double AAnswer[N][N][N];
double BAnswer[N][N];
double CAnswer[N][N];
int min(int, int);
double cache_access3(double* x, double y);
double cache_access4(double* x);
double cache_access5(double* x);
double cache_access6(double* x);
double cache_access7(double* x, double y);
void optimize_meAnswer() {
    int TILESIZE = 20;
    for (int i = 0; i < N; i += TILESIZE) {
        for (int j = 0; j < N; j++) {
            for (int ii = i; ii < min(N, (i + TILESIZE)); ii++) {
                cache_access3(&(CAnswer[ii][j]), 0.0);
            }
            for (int k = 0; k < N; k++) {
                for (int ii = i; ii < min(N, (i + TILESIZE)); ii++) {
                    cache_access7(&(CAnswer[ii][j]), cache_access4(&(CAnswer[ii][j])) + (cache_access5(&(BAnswer[ii][0])) * cache_access6(&(AAnswer[k][j][ii]))));
                }
            }
        }
    }
}






























