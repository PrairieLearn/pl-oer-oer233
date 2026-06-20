#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long hillsQuestionAddressOffset;
extern unsigned long hillsAnswerAddressOffset;
extern unsigned long total_antsQuestionAddressOffset;
extern unsigned long total_antsAnswerAddressOffset;

int cache_access0(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_antsQuestionAddressOffset);
   *x = y;
   return *x;
}

int cache_access1(int* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_antsQuestionAddressOffset);
   return *x;
}

int cache_access2(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - hillsQuestionAddressOffset);
   return *x;
}

int cache_access3(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_antsQuestionAddressOffset);
   *x = y;
   return *x;
}

int cache_access4(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_antsAnswerAddressOffset);
   *x = y;
   return *x;
}

int cache_access5(int* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_antsAnswerAddressOffset);
   return *x;
}

int cache_access6(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - hillsAnswerAddressOffset);
   return *x;
}

int cache_access7(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_antsAnswerAddressOffset);
   *x = y;
   return *x;
}

