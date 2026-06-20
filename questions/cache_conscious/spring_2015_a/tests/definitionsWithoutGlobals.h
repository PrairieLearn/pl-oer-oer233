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





