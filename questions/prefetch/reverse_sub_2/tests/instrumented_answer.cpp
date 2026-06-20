extern unsigned long AAnswerAddressOffset;
void builtin_prefetch(unsigned long addr);
#define N 100000

int AAnswer[N];
int resultAnswer = 0;
void builtin_prefetch(const void *addr);
int cache_access1(int* x);
void reverseSubAnswer(){
    for (int i=N-1; i >= 0; i-=4){
        builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&AAnswer[i-128])) - AAnswerAddressOffset);
        resultAnswer = resultAnswer - (cache_access1(&(AAnswer[i])));
    }
}

















