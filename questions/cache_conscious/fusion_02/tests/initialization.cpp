#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern double AQuestion[N];
extern double BQuestion[N];
extern double CQuestion[N];
extern double DQuestion[N];
extern double EQuestion[N];
extern double AAnswer[N];
extern double BAnswer[N];
extern double CAnswer[N];
extern double DAnswer[N];
extern double EAnswer[N];
extern double ASubmission[N];
extern double BSubmission[N];
extern double CSubmission[N];
extern double DSubmission[N];
extern double ESubmission[N];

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

void initC(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      CQuestion[i] = i;
      CAnswer[i] = i;
      CSubmission[i] = i;
   }
}

void initD(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      DQuestion[i] = i;
      DAnswer[i] = i;
      DSubmission[i] = i;
   }
}

void initE(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      EQuestion[i] = i;
      EAnswer[i] = i;
      ESubmission[i] = i;
   }
}


bool compare(){
   double tol = 0.001;
   
   for (int i = 0; i < N; i++) {
      double Adiff = ASubmission[i] - AAnswer[i];
      double Bdiff = BSubmission[i] - BAnswer[i];
      double Cdiff = CSubmission[i] - CAnswer[i];
      double Ddiff = DSubmission[i] - DAnswer[i];
      double Ediff = ESubmission[i] - EAnswer[i];

      if (Adiff > tol || Adiff < -tol) {
         return false;
      }

      if (Bdiff > tol || Bdiff < -tol) {
         return false;
      }

      if (Cdiff > tol || Cdiff < -tol) {
         return false;
      }

      if (Ddiff > tol || Ddiff < -tol) {
         return false;
      }

      if (Ediff > tol || Ediff < -tol) {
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
