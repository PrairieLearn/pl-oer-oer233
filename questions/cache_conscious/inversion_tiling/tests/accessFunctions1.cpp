#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long xQuestionAddressOffset;
extern unsigned long xAnswerAddressOffset;
extern unsigned long yQuestionAddressOffset;
extern unsigned long yAnswerAddressOffset;

int cache_access0(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - xQuestionAddressOffset);
   return *x;
}

int cache_access1(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - yQuestionAddressOffset);
   *x = y;
   return *x;
}

int cache_access2(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - xAnswerAddressOffset);
   return *x;
}

int cache_access3(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - yAnswerAddressOffset);
   *x = y;
   return *x;
}

