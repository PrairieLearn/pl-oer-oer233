#define N 30000

double AQuestion[N];
double BQuestion[N];

double total_sumQuestion = 0;
double cache_access0(double* x);
double cache_access1(double* x);
void optimize_meQuestion() {
    for (int i = 0; i < N; i += 20) {
        for (int j = 0; j < N; j += 20) {
            total_sumQuestion = total_sumQuestion + (cache_access0(&(AQuestion[i])) * cache_access1(&(BQuestion[j])));
        }
    }
}




















