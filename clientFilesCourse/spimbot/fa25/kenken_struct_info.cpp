enum Operations : unsigned int {
  NONE = 0,
  ADD = 1,
  SUB = 2,
  MUL = 3,
  DIV = 4,
};

#define EMPTY 0

struct cage_t {
  // 0, 1, 2, 3, 4 for Operations
  char operation;
  // what we want to reach in the arithmetic
  unsigned target;
  // how many cells are in the cage
  unsigned num_cell;
  // an array of indices (row * size + col) for the cage
  unsigned *positions;
};

struct cell_t {
  // value 0 indicates that it is unset
  unsigned int value;
  // all the possible values left
  unsigned int domain;
  // a pointer to the cage
  struct cage_t *cage;
};

struct puzzle_t {
  unsigned size;
  struct cell_t *grid;
};