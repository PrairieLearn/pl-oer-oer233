extern unsigned long yQuestionAddressOffset;
extern unsigned long xQuestionAddressOffset;

#define N 250

int xQuestion[N][N];
int yQuestion[N][N][10];
int cache_access0(int* x);
int cache_access1(int* x, int y);
void optimizeMeQuestion() {
    for (int k = 0; k < 10; k++) {
        for (int j = 0; j < N; j++) {
            for (int i = 0; i < N; i++) {
                cache_access1(&(yQuestion[i][j][k]), k * cache_access0(&(xQuestion[i][j])));
            }
        }
    }
}
