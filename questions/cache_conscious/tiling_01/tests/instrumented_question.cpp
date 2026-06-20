extern unsigned long BQuestionAddressOffset;
extern unsigned long AQuestionAddressOffset;
#define N 10000

int AQuestion[N];
int BQuestion[N];
int accumQuestion;
int cache_access0(int* x);
int cache_access1(int* x);
void optimizeMeQuestion() {
    for (int i = 0 ; i < N ; i += 10) {
        for (int j = 0 ; j < N ; j += 10) {
            accumQuestion = accumQuestion + (cache_access0(&(AQuestion[i])) * cache_access1(&(BQuestion[j])));
        }
    }
}
