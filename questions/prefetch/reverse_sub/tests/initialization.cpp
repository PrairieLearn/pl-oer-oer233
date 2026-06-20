#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern int AQuestion[N];
extern int resultQuestion;
extern int AAnswer[N];
extern int resultAnswer;
extern int ASubmission[N];
extern int resultSubmission;

void initA(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < N; i++) {
       AQuestion[i] = i;
       AAnswer[i] = i;
       ASubmission[i] = i;
   }
}

void initresult(int caseNum){
   // initialize all three copies to the same values. 
   resultQuestion = 0;
   resultAnswer = 0;
   resultSubmission = 0;
}


bool compare(){
    double tol = 0.001;
    double result_diff = resultAnswer - resultSubmission;

    if (result_diff > tol || result_diff < -tol) {
        return false;
    }

    for (int i = 0; i < N; i++) {
        double adiff = AAnswer[i] - ASubmission[i];
        if (adiff > tol || adiff < -tol) {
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
