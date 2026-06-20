#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern int AQuestion[N];
extern int BQuestion[N];
extern int CQuestion[N];
extern int resultQuestion;
extern int AAnswer[N];
extern int BAnswer[N];
extern int CAnswer[N];
extern int resultAnswer;
extern int ASubmission[N];
extern int BSubmission[N];
extern int CSubmission[N];
extern int resultSubmission;

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      AQuestion[i] = i;
      ASubmission[i] = i;
      AAnswer[i] = i;
   }
}

void initB(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      BQuestion[i] = i;
      BSubmission[i] = i;
      BAnswer[i] = i;
   }
}

void initC(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      CQuestion[i] = i;
      CSubmission[i] = i;
      CAnswer[i] = i;
   }
}

void initresult(int caseNum){
   // initialize all three copies to the same values. 
   resultQuestion = 0;
   resultSubmission = 0;
   resultAnswer = 0;
}


bool compare(){
   double tol = 0.001;

   double resultDiff = resultSubmission - resultAnswer;
   if (resultDiff > tol || resultDiff < -tol) {
      return false;
   }

   for (int i = 0; i < N; i++) {
      double adiff = ASubmission[i] - AAnswer[i];
      double bdiff = BSubmission[i] - BAnswer[i];
      double cdiff = CSubmission[i] - CAnswer[i];

      if (adiff > tol || adiff < -tol || bdiff > tol || bdiff < -tol || cdiff > tol || cdiff < -tol) {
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
