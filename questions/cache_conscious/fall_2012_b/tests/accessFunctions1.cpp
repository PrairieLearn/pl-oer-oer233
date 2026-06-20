#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long AQuestionAddressOffset;
extern unsigned long AAnswerAddressOffset;
extern unsigned long BQuestionAddressOffset;
extern unsigned long BAnswerAddressOffset;
extern unsigned long CQuestionAddressOffset;
extern unsigned long CAnswerAddressOffset;

double cache_access0(double* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   return *x;
}

double cache_access1(double* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   return *x;
}

double cache_access2(double* x, double y){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CQuestionAddressOffset);
   *x = y;
   return *x;
}

double cache_access3(double* x, double y){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CAnswerAddressOffset);
   *x = y;
   return *x;
}

double cache_access4(double* x){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CAnswerAddressOffset);
   return *x;
}

double cache_access5(double* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   return *x;
}

double cache_access6(double* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   return *x;
}

double cache_access7(double* x, double y){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CAnswerAddressOffset);
   *x = y;
   return *x;
}

