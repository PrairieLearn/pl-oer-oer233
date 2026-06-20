extern unsigned long AQuestionAddressOffset;
void builtin_prefetch(unsigned long addr);
#define N 100000

int AQuestion[N];
int resultQuestion = 0;
int cache_access0(int* x);
void reverseSubQuestion(){
    for (int i=N-1; i >= 0; i-=4){
        resultQuestion = resultQuestion - (cache_access0(&(AQuestion[i])));
    }
}















