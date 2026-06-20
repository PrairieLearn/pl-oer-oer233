extern unsigned long DAnswerAddressOffset;
extern unsigned long CAnswerAddressOffset;
extern unsigned long BAnswerAddressOffset;
extern unsigned long AAnswerAddressOffset;
void builtin_prefetch(unsigned long addr);
#define N 750
#define m 2

float AAnswer[N][N];
float BAnswer[N];
float CAnswer[N][N];
float DAnswer[N];
void builtin_prefetch(const void *addr);
float cache_access7(float* x);
float cache_access8(float* x, float y);
float cache_access9(float* x);
float cache_access10(float* x, float y);
float cache_access11(float* x);
float cache_access12(float* x);
float cache_access13(float* x, float y);
void optimize_meAnswer() {
    for (int i = 0; i < N; i++) {
        builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&AAnswer[0][i+32])) - AAnswerAddressOffset);
        builtin_prefetch((1 << 30) * 1 + ((unsigned long)(&BAnswer[i+32])) - BAnswerAddressOffset);
        cache_access8(&(BAnswer[i]), cache_access7(&(AAnswer[0][i])));
    }
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&AAnswer[i][j+32])) - AAnswerAddressOffset);
            builtin_prefetch((1 << 30) * 2 + ((unsigned long)(&CAnswer[i][j+32])) - CAnswerAddressOffset);
            cache_access10(&(AAnswer[i][j]), m * cache_access9(&(CAnswer[i][j])));
        }
    }
    for (int i = 0; i < N; i++) {
        builtin_prefetch((1 << 30) * 1 + ((unsigned long)(&BAnswer[i+32])) - BAnswerAddressOffset);
        builtin_prefetch((1 << 30) * 3 + ((unsigned long)(&DAnswer[i+32])) - DAnswerAddressOffset);
        cache_access13(&(DAnswer[i]), cache_access11(&(BAnswer[i])) * cache_access12(&(BAnswer[i])));
    }
}





















































