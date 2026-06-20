extern unsigned long yAnswerAddressOffset;
extern unsigned long xAnswerAddressOffset;

#define N 250

int xAnswer[N][N];
int yAnswer[N][N][10];
int cache_access2(int* x);
int cache_access3(int* x, int y);
void optimizeMeAnswer() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            for (int k = 0; k < 10; k++) {
                cache_access3(&(yAnswer[i][j][k]), k * cache_access2(&(xAnswer[i][j])));
            }
        }
    }
}
