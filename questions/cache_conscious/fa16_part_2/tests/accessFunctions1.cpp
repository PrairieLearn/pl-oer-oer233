#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long presentsQuestionAddressOffset;
extern unsigned long presentsAnswerAddressOffset;

float cache_access0(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - presentsQuestionAddressOffset);
   return *x;
}

float cache_access1(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - presentsQuestionAddressOffset);
   return *x;
}

float cache_access2(float* x, float y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - presentsQuestionAddressOffset);
   *x = y;
   return *x;
}

float cache_access3(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - presentsQuestionAddressOffset);
   return *x;
}

float cache_access4(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - presentsAnswerAddressOffset);
   return *x;
}

float cache_access5(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - presentsAnswerAddressOffset);
   return *x;
}

float cache_access6(float* x, float y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - presentsAnswerAddressOffset);
   *x = y;
   return *x;
}

