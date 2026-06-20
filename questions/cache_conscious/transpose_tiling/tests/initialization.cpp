#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern int AQuestion[N][N];
extern int BQuestion[N][N];
extern int AAnswer[N][N];
extern int BAnswer[N][N];
extern int ASubmission[N][N];
extern int BSubmission[N][N];

void initA(int caseNum){
   for (int i = 0; i < N; i++) {
       for (int j = 0; j < N; j++) {
           AQuestion[i][j] = i + j;
           // AAnswer[i][j] = i + j;
           ASubmission[i][j] = i + j;
       }
   }
}

void initB(int caseNum){
   for (int i = 0; i < N; i++) {
       for (int j = 0; j < N; j++) {
           BQuestion[i][j] = i + j;
           // BAnswer[i][j] = i + j;
           BSubmission[i][j] = i + j;
       }
   }
}


bool compare(){
    for (int i = 0; i < N; i++) {
       for (int j = 0; j < N; j++) {
           if (BQuestion[i][j] != BSubmission[i][j]){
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
