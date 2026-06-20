extern unsigned long BAnswerAddressOffset;
extern unsigned long AAnswerAddressOffset;
#define N 10000

int AAnswer[N];
int BAnswer[N];
int accumAnswer;
int min(int, int);
int cache_access2(int* x);
int cache_access3(int* x);
void optimizeMeAnswer() {
    int TILE_SIZE = 250;
    for (int j = 0; j < N; j += TILE_SIZE) {
        for (int i = 0; i < N; i+=10) {
            for (int jj = j; jj < min(j + TILE_SIZE, N); jj += 10) {
                accumAnswer = accumAnswer + (cache_access2(&(AAnswer[i])) * cache_access3(&(BAnswer[jj])));
            }
        }
    }
}
