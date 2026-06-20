extern unsigned long CAnswerAddressOffset;
extern unsigned long BAnswerAddressOffset;
extern unsigned long AAnswerAddressOffset;
void builtin_prefetch(unsigned long addr);
#define N 100000

int AAnswer[N];
int BAnswer[N];
int CAnswer[N];
int resultAnswer;
void builtin_prefetch(const void *addr);
int cache_access3(int* x);
int cache_access4(int* x);
int cache_access5(int* x);
void productSumAnswer() {
    for (int i = 0; i < N; i++) {
        builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&AAnswer[i + 16])) - AAnswerAddressOffset);
        builtin_prefetch((1 << 30) * 1 + ((unsigned long)(&BAnswer[i + 16])) - BAnswerAddressOffset);
        builtin_prefetch((1 << 30) * 2 + ((unsigned long)(&CAnswer[i + 16])) - CAnswerAddressOffset);
        resultAnswer = resultAnswer + (cache_access3(&(AAnswer[i])) * cache_access4(&(BAnswer[i])) + cache_access5(&(CAnswer[i])));
    }
}

































