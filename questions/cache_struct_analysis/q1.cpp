struct thing {
    char *name;
    int size;
    int color;
    int weight;
};

enum colors {RED, BLUE, GREEN, YELLOW, NUM_COLORS};
struct thing things[100];   // filled somewhere else

int how_heavy_are_things_this_color[NUM_COLORS] = {0};

// loop 1
for (int color = 0 ; color < NUM_COLORS ; color ++) {
    for (int i = 0 ; i < 100 ; i ++) {
        if (things[i].color == color) {           // Color Matching
            how_heavy_are_things_this_color[color] += things[i].weight;
        }
    }
}

// loop 2
struct thing *first_thing_called_foobar = NULL;
for (int i = 0 ; i < 100 ; i ++) {
    if (strcmp("foobar", things[i].name) == 0) {
        first_thing_called_foobar = &things[i];
        break;
    }
}
