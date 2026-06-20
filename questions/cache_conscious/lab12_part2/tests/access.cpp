#include "cachesim.h"

extern CacheSimulator simulator;

int cache_write(int* x, int y){
   simulator.access((unsigned long) x);
   *x = y;
   return *x;
}

int cache_read(int* x){
   simulator.access((unsigned long) x);
   return *x;
}
