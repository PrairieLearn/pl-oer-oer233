#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern struct item presentsQuestion[NUM_PRESENTS];
extern struct item presentsAnswer[NUM_PRESENTS];
extern struct item presentsSubmission[NUM_PRESENTS];

void initpresents(int caseNum){
   // initialize all three copies to the same values.
   for (int i = 0; i < NUM_PRESENTS; i++){
       presentsQuestion[i].best_price = 0;
       presentsAnswer[i].best_price = 0;
       presentsSubmission[i].best_price = 0;
       for (int j = 0; j < NUM_STORES; j++){
           presentsQuestion[i].prices[j] = 20 + j;
           presentsAnswer[i].prices[j] = 20 + j;
           presentsSubmission[i].prices[j] = 20 + j;
       }
   }
}


bool compare(  float resultQuestion, float resultSubmission){
    if (resultQuestion != resultSubmission){
        return false;
    }
    return true;
}

int min(int x, int y){
    if (x < y)
        return x;
    else
        return y;
}

float MIN(float A, float B){
    if (A < B){
        return A;
    }
    else{
        return B;
    }
}
