#include <stdio.h>
#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

unsigned int SIZE;
unsigned int BSIZE;
unsigned int ASSO;
unsigned int PREFETCH_DELAY;

extern int AQuestion[N];
extern int BQuestion[N];
extern int CQuestion[N];
extern int resultQuestion;
extern int AAnswer[N];
extern int BAnswer[N];
extern int CAnswer[N];
extern int resultAnswer;
extern int ASubmission[N];
extern int BSubmission[N];
extern int CSubmission[N];
extern int resultSubmission;

void initA(int caseNum);
void initB(int caseNum);
void initC(int caseNum);
void initresult(int caseNum);
bool compare();

void productSumQuestion() ;
void productSumAnswer() ;
void productSumSubmission() ;


CacheSimulator simulator;
unsigned long AQuestionAddressOffset;
unsigned long AAnswerAddressOffset;
unsigned long ASubmissionAddressOffset;
unsigned long BQuestionAddressOffset;
unsigned long BAnswerAddressOffset;
unsigned long BSubmissionAddressOffset;
unsigned long CQuestionAddressOffset;
unsigned long CAnswerAddressOffset;
unsigned long CSubmissionAddressOffset;

int main(int argc, char *argv[]){
   sscanf(argv[1], "%d", &SIZE);
   sscanf(argv[2], "%d", &BSIZE);
   sscanf(argv[3], "%d", &ASSO);
   sscanf(argv[4], "%d", &PREFETCH_DELAY);

   printf("{\n");
   for (int i = 0; i < 1; i++){
       printf("    \"case%d\": {\n",i);
       // initializations
       initA(i);
       initB(i);
       initC(i);
       initresult(i);

       // copies for answer and submission

       // initializing simulator
       auto cache_config = CacheConfig(SIZE, BSIZE, ASSO, 64);
       auto cache = Cache(cache_config);
       simulator.initialize(&cache);

       AQuestionAddressOffset = ((extract_index((unsigned long) AQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) AQuestion, cache_config)) - ((0 * BSIZE) + 0);
       AAnswerAddressOffset = ((extract_index((unsigned long) AAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) AAnswer, cache_config)) - ((0 * BSIZE) + 0);
       ASubmissionAddressOffset = ((extract_index((unsigned long) ASubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) ASubmission, cache_config)) - ((0 * BSIZE) + 0);
       BQuestionAddressOffset = ((extract_index((unsigned long) BQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) BQuestion, cache_config)) - ((2 * BSIZE) + 0);
       BAnswerAddressOffset = ((extract_index((unsigned long) BAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) BAnswer, cache_config)) - ((2 * BSIZE) + 0);
       BSubmissionAddressOffset = ((extract_index((unsigned long) BSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) BSubmission, cache_config)) - ((2 * BSIZE) + 0);
       CQuestionAddressOffset = ((extract_index((unsigned long) CQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) CQuestion, cache_config)) - ((4 * BSIZE) + 0);
       CAnswerAddressOffset = ((extract_index((unsigned long) CAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) CAnswer, cache_config)) - ((4 * BSIZE) + 0);
       CSubmissionAddressOffset = ((extract_index((unsigned long) CSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) CSubmission, cache_config)) - ((4 * BSIZE) + 0);
       // Code Execution
       productSumQuestion();
       printf("        \"Question\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       productSumAnswer();
       printf("        \"Answer\": {\n");
       printf("            \"Accesses\": %lu,\n", simulator.get_accesses());
       printf("            \"Hits\": %lu\n", simulator.get_hits());
       printf("        },\n");
       simulator.reset();
       productSumSubmission();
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
