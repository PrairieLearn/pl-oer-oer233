#include "definitionsWithoutGlobals.h"
#include<stdlib.h>

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern double AQuestion[N][N];
extern double BQuestion[N][N];
extern double AAnswer[N][N];
extern double BAnswer[N][N];
extern double ASubmission[N][N];
extern double BSubmission[N][N];

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         int temp = rand();
         AAnswer[i][j] = temp;
         AQuestion[i][j] = temp;
         ASubmission[i][j] = temp;
      }
   }
}

void initB(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         int temp = rand();
         BAnswer[i][j] = temp;
         BQuestion[i][j] = temp;
         BSubmission[i][j] = temp;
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
