extern unsigned long CQuestionAddressOffset;
extern unsigned long BQuestionAddressOffset;
extern unsigned long AQuestionAddressOffset;
void builtin_prefetch(unsigned long addr);
#define N 100000

int AQuestion[N];
int BQuestion[N];
int CQuestion[N];
int resultQuestion;
int cache_access0(int* x);
int cache_access1(int* x);
int cache_access2(int* x);
void productSumQuestion() {
    for (int i = 0; i < N; i++) {
        resultQuestion = resultQuestion + (cache_access0(&(AQuestion[i])) * cache_access1(&(BQuestion[i])) + cache_access2(&(CQuestion[i])));
    }
}



























