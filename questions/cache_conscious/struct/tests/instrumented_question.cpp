extern unsigned long total_drillsQuestionAddressOffset;
extern unsigned long drill_sitesQuestionAddressOffset;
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

struct fields drill_sitesQuestion[P];
int total_drillsQuestion[M];
int cache_access0(int* x, int y);
int cache_access1(int* x);
int cache_access2(int* x);
int cache_access3(int* x, int y);
void optimizeMeQuestion() {
    for (int i = 0; i < M; i++) {
        cache_access0(&(total_drillsQuestion[i]), 0);
        for (int j = 0; j < P; j++) {
            cache_access3(&(total_drillsQuestion[i]), cache_access1(&(total_drillsQuestion[i])) + (cache_access2(&(drill_sitesQuestion[j].drills[i]))));
        }
    }
}
























