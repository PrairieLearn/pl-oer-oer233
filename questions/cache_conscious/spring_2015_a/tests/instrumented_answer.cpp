extern unsigned long total_antsAnswerAddressOffset;
extern unsigned long hillsAnswerAddressOffset;
void builtin_prefetch(unsigned long addr);
#define NUM_ANT_TYPES 16
#define DIRECTIONS 8
#define NUM_HILLS_RECORDED 81000

struct anthill {
    float longitude;
    float latitude;
    int tunnels[DIRECTIONS];
    int ant_count[NUM_ANT_TYPES];
    char loc_name[24];
};

struct anthill hillsAnswer[NUM_HILLS_RECORDED];
int total_antsAnswer[NUM_ANT_TYPES];
void builtin_prefetch(const void *addr);
int cache_access4(int* x, int y);
int cache_access5(int* x);
int cache_access6(int* x);
int cache_access7(int* x, int y);
void optimize_meAnswer() {
    for (int i = 0; i < NUM_ANT_TYPES; i++) {
        cache_access4(&(total_antsAnswer[i]), 0);
    }
    for (int j = 0; j < NUM_HILLS_RECORDED; j++) {
        for (int i = 0; i < NUM_ANT_TYPES; i++) {
            builtin_prefetch((1 << 30) * 0 + ((unsigned long)(&(hillsAnswer[j+1].ant_count[i]))) - hillsAnswerAddressOffset);
            cache_access7(&(total_antsAnswer[i]), cache_access5(&(total_antsAnswer[i])) + (cache_access6(&(hillsAnswer[j].ant_count[i]))));
        }
    }
}


























