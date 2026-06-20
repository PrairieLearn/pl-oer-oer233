#include "definitionsWithoutGlobals.h"

extern unsigned int SIZE;
extern unsigned int BSIZE;
extern unsigned int ASSO;
extern unsigned int PREFETCH_DELAY;

extern struct fields drill_sitesQuestion[P];
extern int total_drillsQuestion[M];
extern struct fields drill_sitesAnswer[P];
extern int total_drillsAnswer[M];
extern struct fields drill_sitesSubmission[P];
extern int total_drillsSubmission[M];

void initdrill_sites(int caseNum){
   // initialize all three copies to the same values.
   for (int i = 0; i < P; i++) {
       drill_sitesQuestion[i].longitude = i;
       drill_sitesQuestion[i].latitude = i;
       drill_sitesAnswer[i].longitude = i;
       drill_sitesAnswer[i].latitude = i;
       drill_sitesSubmission[i].longitude = i;
       drill_sitesSubmission[i].latitude = i;

       for (int j = 0; j < M; j++) {
           drill_sitesQuestion[i].drills[j] = i + j;
           drill_sitesAnswer[i].drills[j] = i + j;
           drill_sitesSubmission[i].drills[j] = i + j;
       }

       for (int k = 0; k < 24; k++) {
           drill_sitesQuestion[i].location[k] = i + k;
           drill_sitesAnswer[i].location[k] = i + k;
           drill_sitesSubmission[i].location[k] = i + k;
       }
   }
}

void inittotal_drills(int caseNum){
   // initialize all three copies to the same values.
   for (int i = 0; i < M; i++) {
       total_drillsQuestion[i] = i;
       total_drillsAnswer[i] = i;
       total_drillsSubmission[i] = i;
   }
}


bool compare(){
  for (int i = 0; i < M; i++) {
      if (total_drillsQuestion[i] != total_drillsSubmission[i]){
          return false;
      };
  }

   return true;
}

int min(int x, int y){
    if (x < y)
        return x;
    else
        return y;
}
