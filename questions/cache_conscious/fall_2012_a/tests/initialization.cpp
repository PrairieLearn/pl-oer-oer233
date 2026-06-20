#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern float AQuestion[N][N];
extern float BQuestion[N][N];
extern float AAnswer[N][N];
extern float BAnswer[N][N];
extern float ASubmission[N][N];
extern float BSubmission[N][N];

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         AAnswer[i][j] = i + j;
         AQuestion[i][j] = i + j;
         ASubmission[i][j] = i + j;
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


bool compare(){
   double tol = 0.001; 

   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         double adiff = AAnswer[i][j] - ASubmission[i][j];
         double bdiff = BAnswer[i][j] - BSubmission[i][j];

         if (adiff > tol || adiff < -tol || bdiff > tol || bdiff < -tol) {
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
