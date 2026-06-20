#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long AQuestionAddressOffset;
extern unsigned long AAnswerAddressOffset;

int cache_access0(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   return *x;
}

int cache_access1(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   return *x;
}

