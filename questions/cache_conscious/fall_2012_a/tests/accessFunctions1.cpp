#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long AQuestionAddressOffset;
extern unsigned long AAnswerAddressOffset;
extern unsigned long BQuestionAddressOffset;
extern unsigned long BAnswerAddressOffset;

float cache_access0(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   return *x;
}

float cache_access1(float* x, float y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   *x = y;
   return *x;
}

float cache_access2(float* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   return *x;
}

float cache_access3(float* x, float y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   *x = y;
   return *x;
}

float cache_access4(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   return *x;
}

float cache_access5(float* x, float y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   *x = y;
   return *x;
}

float cache_access6(float* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   return *x;
}

float cache_access7(float* x, float y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   *x = y;
   return *x;
}

