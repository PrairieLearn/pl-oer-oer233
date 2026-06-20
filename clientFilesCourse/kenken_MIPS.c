#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <assert.h>

const unsigned char NONE = 0;
const unsigned char ADD = 1;
const unsigned char SUB = 2;
const unsigned char MUL = 3;
const unsigned char DIV = 4;


const unsigned SIZE = 3;
const unsigned NUM_CAGES = 5;
const unsigned MAX_GROUP_SIZE = 4;
char _cages[SIZE*SIZE] = {0, 1, 1, /* */ 0, 2, 3, /* */ 4, 2, 2};
char _values[NUM_CAGES] = {1, 4, 6, 2, 1};
char _ops[NUM_CAGES] = {SUB, ADD, ADD, NONE, NONE};


struct cage_t {
  char operation;
  unsigned target;
  unsigned num_cell;
  unsigned *positions;
};

struct cell_t {
  unsigned int domain;
  struct cage_t *cage;
};

struct puzzle_t { 
  unsigned size;
  struct cell_t *grid;
};

struct recurse_t { 
  struct cell_t *cell;
  struct recurse_t *next;  
};



struct puzzle_t *setup_board(bool makeMIPS) {
  struct puzzle_t *p = (struct puzzle_t *) malloc(sizeof(struct puzzle_t));
  p->size = SIZE;
  p->grid = (struct cell_t *) malloc(sizeof(struct cell_t) * SIZE * SIZE);
  struct cage_t *cages = (struct cage_t *) malloc(sizeof(struct cage_t) * NUM_CAGES);
  unsigned *positions = (unsigned *) malloc(sizeof(unsigned) * MAX_GROUP_SIZE * NUM_CAGES);
  for (int i = 0; i < NUM_CAGES ; i ++) {
    cages[i].operation = _ops[i];
    cages[i].target = _values[i];
    cages[i].num_cell = 0;
    cages[i].positions = &positions[i * MAX_GROUP_SIZE];
  }
  for (int i = 0; i < SIZE * SIZE ; i ++) {
    unsigned cage_idx = _cages[i];
    struct cage_t *cage = &cages[cage_idx];
    p->grid[i].domain = ((1 << SIZE) - 1) << 1;
    p->grid[i].cage = cage;
    cage->positions[cage->num_cell] = i;
    cage->num_cell ++;
  }

  if (makeMIPS) {
    for (int i = 0; i < NUM_CAGES; i ++) {
      struct cage_t *cage = &cages[i];
      printf("positions%d: .word ", i);
      for (int j = 0 ; j < cage->num_cell ; j ++) {
	printf(" %d", cage->positions[j]);
      }
      printf("\ncage%d: .word  %d %d %d positions%d\n", i, cage->operation, cage->target, cage->num_cell, i);
    }
    printf("grid:\n");
    for (int i = 0; i < SIZE * SIZE ; i ++) {
      printf(".word 0x%x cage%d\n", p->grid[i].domain, _cages[i]);
    }
    printf("puzzle: .word %d grid\n", SIZE);
  }    
  
  return p;
}

// print the board with the hex values at each position.
void print_board_hex(struct puzzle_t *p) {
  int size = p->size;
  
  for (int i = 0 ; i < size ; i ++) {
    for (int j = 0 ; j < size ; j ++) {
      unsigned pos = p->grid[size * i + j].domain;
      printf("%x ", pos);
    }
    printf("\n");
  }
}

int single_value(unsigned domain) {
  if (domain == 0 ||  // this would be an error (no bits are set!!)
      domain & (domain - 1)) {   // cute binary trick
    return -1;
  }
  
  int position = 0;
  while (domain != 1) {
    position ++;
    domain = domain >> 1;
  }
  
  return position;
}

// print the board with either the final number in a cell or * if more than 1 possibility still exist
void print_board(struct puzzle_t *p) {
  int size = p->size;
  
  for (int i = 0 ; i < size ; i ++) {
    for (int j = 0 ; j < size ; j ++) {
      unsigned val = single_value(p->grid[size * i + j].domain);
      if (val != -1) {
	printf("%d ", val);
      } else {
	printf("* ");
      }
    }
    printf("\n");
  }
}

int
main() {
  struct puzzle_t *p = setup_board(true);

  printf("\n");
  print_board_hex(p);

  printf("\n");
  print_board(p);
  
  return 0;
}
  
  
