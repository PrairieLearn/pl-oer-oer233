#include <stdio.h>
#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

unsigned int SIZE;
unsigned int BSIZE;
unsigned int ASSO;
unsigned int PREFETCH_DELAY;

extern struct fields drill_sitesQuestion[P];
extern int total_drillsQuestion[M];
extern struct fields drill_sitesAnswer[P];
extern int total_drillsAnswer[M];
extern struct fields drill_sitesSubmission[P];
extern int total_drillsSubmission[M];

void initdrill_sites(int caseNum);
void inittotal_drills(int caseNum);
bool compare();

void optimizeMeQuestion() ;
void optimizeMeAnswer() ;
void optimizeMeSubmission() ;


CacheSimulator simulator;
unsigned long drill_sitesQuestionAddressOffset;
unsigned long drill_sitesAnswerAddressOffset;
unsigned long drill_sitesSubmissionAddressOffset;
unsigned long total_drillsQuestionAddressOffset;
unsigned long total_drillsAnswerAddressOffset;
unsigned long total_drillsSubmissionAddressOffset;

int main(int argc, char *argv[]){
   sscanf(argv[1], "%d", &SIZE);
   sscanf(argv[2], "%d", &BSIZE);
   sscanf(argv[3], "%d", &ASSO);
   sscanf(argv[4], "%d", &PREFETCH_DELAY);

   printf("{\n");
   for (int i = 0; i < 1; i++){
       printf("    \"case%d\": {\n",i);
       // initializations
       initdrill_sites(i);
       inittotal_drills(i);

       // copies for answer and submission

       // initializing simulator
       auto cache_config = CacheConfig(SIZE, BSIZE, ASSO, 64);
       auto cache = Cache(cache_config);
       simulator.initialize(&cache);

       drill_sitesQuestionAddressOffset = ((extract_index((unsigned long) drill_sitesQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) drill_sitesQuestion, cache_config)) - ((0 * BSIZE) + 0);
       drill_sitesAnswerAddressOffset = ((extract_index((unsigned long) drill_sitesAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) drill_sitesAnswer, cache_config)) - ((0 * BSIZE) + 0);
       drill_sitesSubmissionAddressOffset = ((extract_index((unsigned long) drill_sitesSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) drill_sitesSubmission, cache_config)) - ((0 * BSIZE) + 0);
       total_drillsQuestionAddressOffset = ((extract_index((unsigned long) total_drillsQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) total_drillsQuestion, cache_config)) - ((0 * BSIZE) + 0);
       total_drillsAnswerAddressOffset = ((extract_index((unsigned long) total_drillsAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) total_drillsAnswer, cache_config)) - ((0 * BSIZE) + 0);
       total_drillsSubmissionAddressOffset = ((extract_index((unsigned long) total_drillsSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) total_drillsSubmission, cache_config)) - ((0 * BSIZE) + 0);
       // Code Execution
       optimizeMeQuestion();
       printf("        \"Question\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       optimizeMeAnswer();
       printf("        \"Answer\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       optimizeMeSubmission();
       printf("        \"Submission\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();

       // Compare Results
       if (!compare()){
           printf("        \"match\": false\n");
       }
       else{
           printf("        \"match\": true\n");
       }
       printf("    },\n");

       // Calling destructors

   }
   printf("    \"cases\": 1\n");
   printf("}\n");
   return 0;
}

void builtin_prefetch(const void *addr){
   simulator.prefetch((unsigned long) addr, PREFETCH_DELAY);
}

void builtin_prefetch(unsigned long addr){
   simulator.prefetch(addr, PREFETCH_DELAY);
}
