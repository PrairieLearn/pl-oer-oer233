#define N 2000

double AQuestion[N][N];
double BQuestion[N][N];
double cache_access0(double* x);
double cache_access1(double* x, double y);
void optimize_meQuestion() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            cache_access1(&(BQuestion[i][j]), cache_access0(&(AQuestion[j][i])));
        }
    }
}
















