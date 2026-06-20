#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern double AQuestion[N][N];
extern double BQuestion[N][N];
extern double CQuestion[N][N];
extern double DQuestion[N][N];
extern double AAnswer[N][N];
extern double BAnswer[N][N];
extern double CAnswer[N][N];
extern double DAnswer[N][N];
extern double ASubmission[N][N];
extern double BSubmission[N][N];
extern double CSubmission[N][N];
extern double DSubmission[N][N];

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         AQuestion[i][j] = i + j;
         ASubmission[i][j] = i + j;
         AAnswer[i][j] = i + j;
      }
   }
}

void initB(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         BQuestion[i][j] = i + j;
         BSubmission[i][j] = i + j;
         BAnswer[i][j] = i + j;
      }
   }
}

void initC(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         CQuestion[i][j] = i + j;
         CSubmission[i][j] = i + j;
         CAnswer[i][j] = i + j;
      }
   }
}

void initD(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         DQuestion[i][j] = i + j;
         DSubmission[i][j] = i + j;
         DAnswer[i][j] = i + j;
      }
   }
}


bool compare(){
   double tol = 0.001;

   for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) {
         double Adiff = ASubmission[i][j] - AAnswer[i][j];
         double Bdiff = BSubmission[i][j] - BAnswer[i][j];
         double Cdiff = CSubmission[i][j] - CAnswer[i][j];
         double Ddiff = DSubmission[i][j] - DAnswer[i][j];

         if (Adiff > tol || Adiff < -tol || Bdiff > tol || Bdiff < -tol) {
            return false;
         } 

         if (Cdiff > tol || Cdiff < -tol || Ddiff > tol || Ddiff < -tol) {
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
