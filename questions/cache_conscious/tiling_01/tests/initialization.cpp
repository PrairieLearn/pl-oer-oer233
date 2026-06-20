#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern int AQuestion[N];
extern int BQuestion[N];
extern int accumQuestion;
extern int AAnswer[N];
extern int BAnswer[N];
extern int accumAnswer;
extern int ASubmission[N];
extern int BSubmission[N];
extern int accumSubmission;

void initA(int caseNum){
   // initialize all three copies to the same values.
   for (int i = 0; i < N; i++) {
      AQuestion[i] = i;
      AAnswer[i] = i;
      ASubmission[i] = i;
   }
}

void initB(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      BQuestion[i] = i;
      BAnswer[i] = i;
      BSubmission[i] = i;
   }
}

void initaccum(int caseNum){
   // initialize all three copies to the same values. 
   accumQuestion = 0;
   accumAnswer = 0;
   accumSubmission = 0;
}


bool compare(){
   double tol = 0.001;

   double accumDiff = accumSubmission - accumAnswer;

   if (accumDiff > tol || accumDiff < -tol) {
      return false;
   }

   for (int i = 0; i < N; i++) {
      double ADiff = ASubmission[i] - AAnswer[i];
      double BDiff = BSubmission[i] - BAnswer[i];

      if (ADiff > tol || ADiff < -tol || BDiff > tol || BDiff < -tol) {
         return false;
      }
   }

   return true;
}

int min(int x, int y){
    if (x < y)
        return x;
    else
        return y;
}
