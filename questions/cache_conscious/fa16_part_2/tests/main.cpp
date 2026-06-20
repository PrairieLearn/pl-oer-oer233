#include <stdio.h>
#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

unsigned int SIZE;
unsigned int BSIZE;
unsigned int ASSO;
unsigned int PREFETCH_DELAY;

extern struct item presentsQuestion[NUM_PRESENTS];
extern struct item presentsAnswer[NUM_PRESENTS];
extern struct item presentsSubmission[NUM_PRESENTS];

void initpresents(int caseNum);
bool compare(  float resultQuestion, float resultSubmission);

float optimize_meQuestion();
float optimize_meAnswer();
float optimize_meSubmission();


CacheSimulator simulator;
unsigned long presentsQuestionAddressOffset;
unsigned long presentsAnswerAddressOffset;
unsigned long presentsSubmissionAddressOffset;

int main(int argc, char *argv[]){
   sscanf(argv[1], "%d", &SIZE);
   sscanf(argv[2], "%d", &BSIZE);
   sscanf(argv[3], "%d", &ASSO);
   sscanf(argv[4], "%d", &PREFETCH_DELAY);

   printf("{\n");
   for (int i = 0; i < 1; i++){
       printf("    \"case%d\": {\n",i);
       // initializations
       initpresents(i);

       // copies for answer and submission

       // initializing simulator
       auto cache_config = CacheConfig(SIZE, BSIZE, ASSO, 64);
       auto cache = Cache(cache_config);
       simulator.initialize(&cache);

       presentsQuestionAddressOffset = ((extract_index((unsigned long) presentsQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) presentsQuestion, cache_config)) - ((0 * BSIZE) + 0);
       presentsAnswerAddressOffset = ((extract_index((unsigned long) presentsAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) presentsAnswer, cache_config)) - ((0 * BSIZE) + 0);
       presentsSubmissionAddressOffset = ((extract_index((unsigned long) presentsSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) presentsSubmission, cache_config)) - ((0 * BSIZE) + 0);
       // Code Execution
       float resultQuestion = optimize_meQuestion();
       printf("        \"Question\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       float resultAnswer = optimize_meAnswer();
       printf("        \"Answer\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       float resultSubmission = optimize_meSubmission();
       printf("        \"Submission\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();

       // Compare Results
       if (!compare(resultQuestion, resultSubmission)){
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
