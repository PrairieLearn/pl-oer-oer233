extern unsigned long BAnswerAddressOffset;
extern unsigned long AAnswerAddressOffset;
#define N 2000

int AAnswer[N][N];
int BAnswer[N][N];
int min(int, int);
int cache_access2(int* x);
int cache_access3(int* x, int y);
void transposeAnswer() {
    // int TILE_SIZE = 64;
    // for (int j = 0; j < N; j += TILE_SIZE) {
    //     for (int i = 0; i < N; i++) {
    //         for (int jj = j; jj < min(N, j + TILE_SIZE); jj++) {
    //             cache_access3(&(BAnswer[i][jj]), cache_access2(&(AAnswer[jj][i])));
    //         }
    //     }
    // }
}
