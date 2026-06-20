#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long AQuestionAddressOffset;
extern unsigned long AAnswerAddressOffset;
extern unsigned long BQuestionAddressOffset;
extern unsigned long BAnswerAddressOffset;
extern unsigned long CQuestionAddressOffset;
extern unsigned long CAnswerAddressOffset;
extern unsigned long DQuestionAddressOffset;
extern unsigned long DAnswerAddressOffset;

float cache_access0(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   return *x;
}

float cache_access1(float* x, float y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   *x = y;
   return *x;
}

float cache_access2(float* x){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CQuestionAddressOffset);
   return *x;
}

float cache_access3(float* x, float y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   *x = y;
   return *x;
}

float cache_access4(float* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   return *x;
}

float cache_access5(float* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   return *x;
}

float cache_access6(float* x, float y){
   simulator.access((1 << 30) * 3 + ((unsigned long) x) - DQuestionAddressOffset);
   *x = y;
   return *x;
}

float cache_access7(float* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   return *x;
}

float cache_access8(float* x, float y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   *x = y;
   return *x;
}

float cache_access9(float* x){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CAnswerAddressOffset);
   return *x;
}

float cache_access10(float* x, float y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   *x = y;
   return *x;
}

float cache_access11(float* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   return *x;
}

float cache_access12(float* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   return *x;
}

float cache_access13(float* x, float y){
   simulator.access((1 << 30) * 3 + ((unsigned long) x) - DAnswerAddressOffset);
   *x = y;
   return *x;
}

