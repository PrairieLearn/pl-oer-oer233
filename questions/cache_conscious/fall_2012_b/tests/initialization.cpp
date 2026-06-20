#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern double AQuestion[N][N][N];
extern double BQuestion[N][N];
extern double CQuestion[N][N];
extern double AAnswer[N][N][N];
extern double BAnswer[N][N];
extern double CAnswer[N][N];
extern double ASubmission[N][N][N];
extern double BSubmission[N][N];
extern double CSubmission[N][N];

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         for (int k = 0; k < N; k++) {
            AAnswer[i][j][k] = i + j + k;
            AQuestion[i][j][k] = i + j + k;
            ASubmission[i][j][k] = i + j + k;
         }
      }
   }
}

void initB(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         BAnswer[i][j] = i + j;
         BQuestion[i][j] = i + j;
         BSubmission[i][j] = i + j;
      }
   }
}

void initC(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         CAnswer[i][j] = i + j;
         CQuestion[i][j] = i + j;
         CSubmission[i][j] = i + j;
      }
   }
}


bool compare(){
   double tol = 0.001;

   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         double bdiff = BAnswer[i][j] - BSubmission[i][j];
         double cdiff = CAnswer[i][j] - CSubmission[i][j];

         if (bdiff > tol || bdiff < -tol || cdiff > tol || cdiff < -tol) {
            return false;
         }

         for (int k = 0; k < N; k++) {
            double adiff = AAnswer[i][j][k] - ASubmission[i][j][k];

            if (adiff > tol || adiff < -tol) {
               return false;
            }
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
