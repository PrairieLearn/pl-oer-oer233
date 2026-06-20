#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern double AQuestion[N];
extern double BQuestion[N];
extern double total_sumQuestion;
extern double AAnswer[N];
extern double BAnswer[N];
extern double total_sumAnswer;
extern double ASubmission[N];
extern double BSubmission[N];
extern double total_sumSubmission;

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      AAnswer[i] = i;
      AQuestion[i] = i;
      ASubmission[i] = i;
   }
}

void initB(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      BAnswer[i] = i;
      BQuestion[i] = i;
      BSubmission[i] = i;
   }
}

void inittotal_sum(int caseNum){
   // initialize all three copies to the same values. 
   total_sumAnswer = 0;
   total_sumQuestion = 0;
   total_sumSubmission = 0;
}

bool compare() {
   return total_sumAnswer - total_sumSubmission < 0.001;
}

int min(int x, int y){
    if (x < y)
        return x;
    else
        return y;
}
