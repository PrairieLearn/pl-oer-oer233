#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

extern CacheSimulator simulator;
extern unsigned long drill_sitesQuestionAddressOffset;
extern unsigned long drill_sitesAnswerAddressOffset;
extern unsigned long total_drillsQuestionAddressOffset;
extern unsigned long total_drillsAnswerAddressOffset;

int cache_access0(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_drillsQuestionAddressOffset);
   *x = y;
   return *x;
}

int cache_access1(int* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_drillsQuestionAddressOffset);
   return *x;
}

int cache_access2(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - drill_sitesQuestionAddressOffset);
   return *x;
}

int cache_access3(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_drillsQuestionAddressOffset);
   *x = y;
   return *x;
}

int cache_access4(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_drillsAnswerAddressOffset);
   *x = y;
   return *x;
}

int cache_access5(int* x){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_drillsAnswerAddressOffset);
   return *x;
}

int cache_access6(int* x){
   simulator.access((1 << 30) * 0 + ((unsigned long) x) - drill_sitesAnswerAddressOffset);
   return *x;
}

int cache_access7(int* x, int y){
   simulator.access((1 << 30) * 1 + ((unsigned long) x) - total_drillsAnswerAddressOffset);
   *x = y;
   return *x;
}

