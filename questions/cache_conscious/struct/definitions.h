#define M 16
#define N 8
#define P 64000

struct fields {
    float longitude, latitude;
    int wells[N];
    int drills[M];
    char location[24];
};

struct fields drill_sites[P];
int total_drills[M];