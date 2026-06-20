#define N 100

double AQuestion[N][N][N];
double BQuestion[N][N];
double CQuestion[N][N];
double cache_access0(double* x);
double cache_access1(double* x);
double cache_access2(double* x, double y);
void optimize_meQuestion() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            double temp = 0.0;
            for (int k = 0; k < N; k++) {
                temp = temp + (cache_access0(&(BQuestion[i][0])) * cache_access1(&(AQuestion[k][j][i])));
            }
            cache_access2(&(CQuestion[i][j]), temp);
        }
    }
}























