#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern float AQuestion[N][N];
extern float BQuestion[N];
extern float CQuestion[N][N];
extern float DQuestion[N];
extern float AAnswer[N][N];
extern float BAnswer[N];
extern float CAnswer[N][N];
extern float DAnswer[N];
extern float ASubmission[N][N];
extern float BSubmission[N];
extern float CSubmission[N][N];
extern float DSubmission[N];

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         ASubmission[i][j] = i + j;
         AQuestion[i][j] = i + j;
         AAnswer[i][j] = i + j;
      }
   }
}

void initB(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      BSubmission[i] = i;
      BQuestion[i] = i;
      BAnswer[i] = i;
   }
}

void initC(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         CSubmission[i][j] = i + j;
         CQuestion[i][j] = i + j;
         CAnswer[i][j] = i + j;
      }
   }
}

void initD(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      DSubmission[i] = i;
      DQuestion[i] = i;
      DAnswer[i] = i;
   }
}


bool compare(){
   double tol = 0.001;

   for (int i = 0; i < N; i++) {
      double bdiff = BAnswer[i] - BSubmission[i];
      double ddiff = DAnswer[i] - DSubmission[i];

      if (bdiff > tol || bdiff < -tol || ddiff > tol || ddiff < -tol) {
         return false;
      }

      for (int j = 0; j < N; j++) {
         double adiff = AAnswer[i][j] - ASubmission[i][j];
         double cdiff = CAnswer[i][j] - CSubmission[i][j];

         if (adiff > tol || adiff < -tol || cdiff > tol || cdiff < -tol) {
            return false;
         }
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
