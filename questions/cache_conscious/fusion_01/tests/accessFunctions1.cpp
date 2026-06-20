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

double cache_access0(double* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BQuestionAddressOffset);
   return *x;
}

double cache_access1(double* x){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CQuestionAddressOffset);
   return *x;
}

double cache_access2(double* x, double y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   *x = y;
   return *x;
}

double cache_access3(double* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AQuestionAddressOffset);
   return *x;
}

double cache_access4(double* x){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CQuestionAddressOffset);
   return *x;
}

double cache_access5(double* x, double y){
   simulator.access((1 << 30) * 3 + ((unsigned long) x) - DQuestionAddressOffset);
   *x = y;
   return *x;
}

double cache_access6(double* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - BAnswerAddressOffset);
   return *x;
}

double cache_access7(double* x){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CAnswerAddressOffset);
   return *x;
}

double cache_access8(double* x, double y){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   *x = y;
   return *x;
}

double cache_access9(double* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - AAnswerAddressOffset);
   return *x;
}

double cache_access10(double* x){
   simulator.access((1 << 30) * 2 + ((unsigned long) x) - CAnswerAddressOffset);
   return *x;
}

double cache_access11(double* x, double y){
   simulator.access((1 << 30) * 3 + ((unsigned long) x) - DAnswerAddressOffset);
   *x = y;
   return *x;
}

