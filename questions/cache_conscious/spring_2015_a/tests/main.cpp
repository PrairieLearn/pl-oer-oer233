#include <stdio.h>
#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

unsigned int SIZE;
unsigned int BSIZE;
unsigned int ASSO;
unsigned int PREFETCH_DELAY;

extern struct anthill hillsQuestion[NUM_HILLS_RECORDED];
extern int total_antsQuestion[NUM_ANT_TYPES];
extern struct anthill hillsAnswer[NUM_HILLS_RECORDED];
extern int total_antsAnswer[NUM_ANT_TYPES];
extern struct anthill hillsSubmission[NUM_HILLS_RECORDED];
extern int total_antsSubmission[NUM_ANT_TYPES];

void inithills(int caseNum);
void inittotal_ants(int caseNum);
bool compare();

void optimize_meQuestion() ;
void optimize_meAnswer() ;
void optimize_meSubmission() ;


CacheSimulator simulator;
unsigned long hillsQuestionAddressOffset;
unsigned long hillsAnswerAddressOffset;
unsigned long hillsSubmissionAddressOffset;
unsigned long total_antsQuestionAddressOffset;
unsigned long total_antsAnswerAddressOffset;
unsigned long total_antsSubmissionAddressOffset;

int main(int argc, char *argv[]){
   sscanf(argv[1], "%d", &SIZE);
   sscanf(argv[2], "%d", &BSIZE);
   sscanf(argv[3], "%d", &ASSO);
   sscanf(argv[4], "%d", &PREFETCH_DELAY);

   printf("{\n");
   for (int i = 0; i < 1; i++){
       printf("    \"case%d\": {\n",i);
       // initializations
       inithills(i);
       inittotal_ants(i);

       // copies for answer and submission

       // initializing simulator
       auto cache_config = CacheConfig(SIZE, BSIZE, ASSO, 64);
       auto cache = Cache(cache_config);
       simulator.initialize(&cache);

       hillsQuestionAddressOffset = ((extract_index((unsigned long) hillsQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) hillsQuestion, cache_config)) - ((0 * BSIZE) + 0);
       hillsAnswerAddressOffset = ((extract_index((unsigned long) hillsAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) hillsAnswer, cache_config)) - ((0 * BSIZE) + 0);
       hillsSubmissionAddressOffset = ((extract_index((unsigned long) hillsSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) hillsSubmission, cache_config)) - ((0 * BSIZE) + 0);
       total_antsQuestionAddressOffset = ((extract_index((unsigned long) total_antsQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) total_antsQuestion, cache_config)) - ((0 * BSIZE) + 0);
       total_antsAnswerAddressOffset = ((extract_index((unsigned long) total_antsAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) total_antsAnswer, cache_config)) - ((0 * BSIZE) + 0);
       total_antsSubmissionAddressOffset = ((extract_index((unsigned long) total_antsSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) total_antsSubmission, cache_config)) - ((0 * BSIZE) + 0);
       // Code Execution
       optimize_meQuestion();
       printf("        \"Question\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       optimize_meAnswer();
       printf("        \"Answer\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       optimize_meSubmission();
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
