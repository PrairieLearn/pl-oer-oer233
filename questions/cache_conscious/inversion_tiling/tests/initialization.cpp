#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern int xQuestion[N][N];
extern int yQuestion[N][N][10];
extern int xAnswer[N][N];
extern int yAnswer[N][N][10];
extern int xSubmission[N][N];
extern int ySubmission[N][N][10];

void initx(int caseNum){
   // initialize all three copies to the same values.
   for (int i = 0; i < N; i++) {
       for (int j = 0; j < N; j++) {
           xQuestion[i][j] = i + j;
           xAnswer[i][j] = i + j;
           xSubmission[i][j] = i + j;
       }
   }
}

void inity(int caseNum){
   // initialize all three copies to the same values.
   for (int i = 0; i < N; i++) {
       for (int j = 0; j < N; j++) {
           for (int k = 0; k < 10; k++) {
                yQuestion[i][j][k] = i + j + k;
                yAnswer[i][j][k] = i + j + k;
                ySubmission[i][j][k] = i + j + k;
           }
       }
   }
}


bool compare(){
    double tol = 0.001;

    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            double xdiff = xSubmission[i][j] - xAnswer[i][j];

            if (xdiff > tol || xdiff < -tol) {
                return false;
            }

            for (int k = 0; k < 10; k++) {
                double ydiff = ySubmission[i][j][k] - yAnswer[i][j][k];

                if (ydiff > tol || ydiff < -tol) {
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
