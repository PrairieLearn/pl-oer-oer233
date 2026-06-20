#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern struct anthill hillsQuestion[NUM_HILLS_RECORDED];
extern int total_antsQuestion[NUM_ANT_TYPES];
extern struct anthill hillsAnswer[NUM_HILLS_RECORDED];
extern int total_antsAnswer[NUM_ANT_TYPES];
extern struct anthill hillsSubmission[NUM_HILLS_RECORDED];
extern int total_antsSubmission[NUM_ANT_TYPES];

void inithills(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < NUM_HILLS_RECORDED; i++) {
      hillsAnswer[i].longitude = (float) i;
      hillsQuestion[i].longitude = (float) i;
      hillsSubmission[i].longitude = (float) i;

      hillsAnswer[i].latitude = (float) i;
      hillsQuestion[i].latitude = (float) i;
      hillsSubmission[i].latitude = (float) i;

      for (int j = 0; j < DIRECTIONS; j++) {
         hillsAnswer[i].tunnels[j] = i+j;
         hillsQuestion[i].tunnels[j] = i+j;
         hillsSubmission[i].tunnels[j] = i+j;
      }

      for (int k = 0; k < NUM_ANT_TYPES; k++) {
         hillsAnswer[i].ant_count[k] = i+k;
         hillsQuestion[i].ant_count[k] = i+k;
         hillsSubmission[i].ant_count[k] = i+k;
      }
   }
}

void inittotal_ants(int caseNum){
   // initialize all three copies to the same values. 
   for (int i = 0; i < NUM_ANT_TYPES; i++) {
      total_antsAnswer[i] = 0;
      total_antsQuestion[i] = 0;
      total_antsSubmission[i] = 0;
   }
}


bool compare(){
   double tol = 0.001;

   for (int i = 0; i < NUM_HILLS_RECORDED; i++) {
      double longdiff = hillsAnswer[i].longitude - hillsSubmission[i].longitude;
      double latdiff = hillsAnswer[i].latitude - hillsSubmission[i].latitude;

      if (longdiff > tol || longdiff < -tol || latdiff > tol || latdiff < -tol) {
         return false;
      }

      for (int j = 0; j < DIRECTIONS; j++) {
         double diff = hillsAnswer[i].tunnels[j] - hillsSubmission[i].tunnels[j];

         if (diff > tol || diff < -tol) {
            return false;
         }
      }

      for (int k = 0; k < NUM_ANT_TYPES; k++) {
         double diff = hillsAnswer[i].ant_count[k] - hillsSubmission[i].ant_count[k];

         if (diff > tol || diff < -tol) {
            return false;
         }
      }
   }

   for (int i = 0; i < NUM_ANT_TYPES; i++) {
      double diff = total_antsSubmission[i] - total_antsAnswer[i];

      if (diff > tol || diff < -tol) {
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
