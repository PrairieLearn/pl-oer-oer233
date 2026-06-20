extern unsigned long BQuestionAddressOffset;
extern unsigned long AQuestionAddressOffset;
#define N 2000

int AQuestion[N][N];
int BQuestion[N][N];
int cache_access0(int* x);
int cache_access1(int* x, int y);
void transposeQuestion() {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            cache_access1(&(BQuestion[i][j]), cache_access0(&(AQuestion[j][i])));
        }
    }
}
