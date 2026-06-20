#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long AQuestionAddressOffset;
extern unsigned long AAnswerAddressOffset;
extern unsigned long BQuestionAddressOffset;
extern unsigned long BAnswerAddressOffset;

int cache_access0(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   return *x;
}

int cache_access1(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   *x = y;
   return *x;
}

int cache_access2(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   return *x;
}

int cache_access3(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   *x = y;
   return *x;
}
