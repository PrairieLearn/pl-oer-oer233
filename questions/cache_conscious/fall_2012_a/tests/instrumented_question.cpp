extern unsigned long BQuestionAddressOffset;
extern unsigned long AQuestionAddressOffset;
void builtin_prefetch(unsigned long addr);
#define N 1500

float AQuestion[N][N];
float BQuestion[N][N];
float cache_access0(float* x);
float cache_access1(float* x, float y);
float cache_access2(float* x);
float cache_access3(float* x, float y);
void optimize_meQuestion() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j += 2) {
            cache_access1(&(AQuestion[i][j]), cache_access0(&(AQuestion[i][j+1])));
            cache_access3(&(BQuestion[j][i]), cache_access2(&(BQuestion[j+1][i])));
        }
    }
}

























