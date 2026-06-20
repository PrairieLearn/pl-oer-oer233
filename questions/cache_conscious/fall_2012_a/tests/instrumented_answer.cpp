extern unsigned long BAnswerAddressOffset;
extern unsigned long AAnswerAddressOffset;
void builtin_prefetch(unsigned long addr);
#define N 1500

float AAnswer[N][N];
float BAnswer[N][N];
void builtin_prefetch(const void *addr);
float cache_access4(float* x);
float cache_access5(float* x, float y);
float cache_access6(float* x);
float cache_access7(float* x, float y);
void optimize_meAnswer() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j += 2) {
            builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&(AAnswer[i][j + 32]))) - AAnswerAddressOffset);
            cache_access5(&(AAnswer[i][j]), cache_access4(&(AAnswer[i][j+1])));
        }
    }
    for (int j = 0; j < N; j += 2) {
        for (int i = 0; i < N; i++) {
            builtin_prefetch((1 << 30) * 1 + ((unsigned long)(&(BAnswer[j][i + 32]))) - BAnswerAddressOffset);
            cache_access7(&(BAnswer[j][i]), cache_access6(&(BAnswer[j+1][i])));
        }
    }
}





























