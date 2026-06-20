extern unsigned long total_drillsAnswerAddressOffset;
extern unsigned long drill_sitesAnswerAddressOffset;
void builtin_prefetch(unsigned long addr);
#define M 16
#define N 8
#define P 64000

struct fields {
    float longitude, latitude;
    int wells[N];
    int drills[M];
    char location[24];
};

struct fields drill_sitesAnswer[P];
int total_drillsAnswer[M];
int cache_access4(int* x, int y);
int cache_access5(int* x);
int cache_access6(int* x);
int cache_access7(int* x, int y);
void optimizeMeAnswer() {
    for (int i = 0; i < M; i++) {
        cache_access4(&(total_drillsAnswer[i]), 0);
    }
    for (int j = 0; j < P; j++) {
        builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&(drill_sitesAnswer[j+1].drills[0]))) - drill_sitesAnswerAddressOffset);
        builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&(drill_sitesAnswer[j+1].drills[8]))) - drill_sitesAnswerAddressOffset);
        builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&(drill_sitesAnswer[j+1].drills[15]))) - drill_sitesAnswerAddressOffset);

        for (int i = 0; i < M; i++) {
            cache_access7(&(total_drillsAnswer[i]), cache_access5(&(total_drillsAnswer[i])) + (cache_access6(&(drill_sitesAnswer[j].drills[i]))));
        }
    }
}
