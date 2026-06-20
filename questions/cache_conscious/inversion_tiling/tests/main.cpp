#include <stdio.h>
#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

unsigned int SIZE;
unsigned int BSIZE;
unsigned int ASSO;
unsigned int PREFETCH_DELAY;

extern int xQuestion[N][N];
extern int yQuestion[N][N][100];
extern int xAnswer[N][N];
extern int yAnswer[N][N][100];
extern int xSubmission[N][N];
extern int ySubmission[N][N][100];

void initx(int caseNum);
void inity(int caseNum);
bool compare();

void optimizeMeQuestion() ;
void optimizeMeAnswer() ;
void optimizeMeSubmission() ;


CacheSimulator simulator;
unsigned long xQuestionAddressOffset;
unsigned long xAnswerAddressOffset;
unsigned long xSubmissionAddressOffset;
unsigned long yQuestionAddressOffset;
unsigned long yAnswerAddressOffset;
unsigned long ySubmissionAddressOffset;

int main(int argc, char *argv[]){
   sscanf(argv[1], "%d", &SIZE);
   sscanf(argv[2], "%d", &BSIZE);
   sscanf(argv[3], "%d", &ASSO);
   sscanf(argv[4], "%d", &PREFETCH_DELAY);

   printf("{\n");
   for (int i = 0; i < 1; i++){
       printf("    \"case%d\": {\n",i);
       // initializations
       initx(i);
       inity(i);

       // copies for answer and submission

       // initializing simulator
       auto cache_config = CacheConfig(SIZE, BSIZE, ASSO, 64);
       auto cache = Cache(cache_config);
       simulator.initialize(&cache);

       xQuestionAddressOffset = ((extract_index((unsigned long) xQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) xQuestion, cache_config)) - ((0 * BSIZE) + 0);
       xAnswerAddressOffset = ((extract_index((unsigned long) xAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) xAnswer, cache_config)) - ((0 * BSIZE) + 0);
       xSubmissionAddressOffset = ((extract_index((unsigned long) xSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) xSubmission, cache_config)) - ((0 * BSIZE) + 0);
       yQuestionAddressOffset = ((extract_index((unsigned long) yQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) yQuestion, cache_config)) - ((0 * BSIZE) + 0);
       yAnswerAddressOffset = ((extract_index((unsigned long) yAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) yAnswer, cache_config)) - ((0 * BSIZE) + 0);
       ySubmissionAddressOffset = ((extract_index((unsigned long) ySubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) ySubmission, cache_config)) - ((0 * BSIZE) + 0);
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
