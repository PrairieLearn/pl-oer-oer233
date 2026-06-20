#include <stdio.h>
#include "definitionsWithoutGlobals.h"
#include "cachesim.h"

unsigned int SIZE;
unsigned int BSIZE;
unsigned int ASSO;
unsigned int PREFETCH_DELAY;

extern double AQuestion[N];
extern double BQuestion[N];
extern double CQuestion[N];
extern double DQuestion[N];
extern double EQuestion[N];
extern double AAnswer[N];
extern double BAnswer[N];
extern double CAnswer[N];
extern double DAnswer[N];
extern double EAnswer[N];
extern double ASubmission[N];
extern double BSubmission[N];
extern double CSubmission[N];
extern double DSubmission[N];
extern double ESubmission[N];

void initA(int caseNum);
void initB(int caseNum);
void initC(int caseNum);
void initD(int caseNum);
void initE(int caseNum);
bool compare();

void optimizeMeQuestion() ;
void optimizeMeAnswer() ;
void optimizeMeSubmission() ;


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
unsigned long DQuestionAddressOffset;
unsigned long DAnswerAddressOffset;
unsigned long DSubmissionAddressOffset;
unsigned long EQuestionAddressOffset;
unsigned long EAnswerAddressOffset;
unsigned long ESubmissionAddressOffset;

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
       initD(i);
       initE(i);

       // copies for answer and submission

       // initializing simulator
       auto cache_config = CacheConfig(SIZE, BSIZE, ASSO, 64);
       auto cache = Cache(cache_config);
       simulator.initialize(&cache);

       AQuestionAddressOffset = ((extract_index((unsigned long) AQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) AQuestion, cache_config)) - ((0 * BSIZE) + 0);
       AAnswerAddressOffset = ((extract_index((unsigned long) AAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) AAnswer, cache_config)) - ((0 * BSIZE) + 0);
       ASubmissionAddressOffset = ((extract_index((unsigned long) ASubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) ASubmission, cache_config)) - ((0 * BSIZE) + 0);
       BQuestionAddressOffset = ((extract_index((unsigned long) BQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) BQuestion, cache_config)) - ((4 * BSIZE) + 0);
       BAnswerAddressOffset = ((extract_index((unsigned long) BAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) BAnswer, cache_config)) - ((4 * BSIZE) + 0);
       BSubmissionAddressOffset = ((extract_index((unsigned long) BSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) BSubmission, cache_config)) - ((4 * BSIZE) + 0);
       CQuestionAddressOffset = ((extract_index((unsigned long) CQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) CQuestion, cache_config)) - ((8 * BSIZE) + 0);
       CAnswerAddressOffset = ((extract_index((unsigned long) CAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) CAnswer, cache_config)) - ((8 * BSIZE) + 0);
       CSubmissionAddressOffset = ((extract_index((unsigned long) CSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) CSubmission, cache_config)) - ((8 * BSIZE) + 0);
       DQuestionAddressOffset = ((extract_index((unsigned long) DQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) DQuestion, cache_config)) - ((12 * BSIZE) + 0);
       DAnswerAddressOffset = ((extract_index((unsigned long) DAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) DAnswer, cache_config)) - ((12 * BSIZE) + 0);
       DSubmissionAddressOffset = ((extract_index((unsigned long) DSubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) DSubmission, cache_config)) - ((12 * BSIZE) + 0);
       EQuestionAddressOffset = ((extract_index((unsigned long) EQuestion, cache_config) * BSIZE) + extract_block_offset((unsigned long) EQuestion, cache_config)) - ((16 * BSIZE) + 0);
       EAnswerAddressOffset = ((extract_index((unsigned long) EAnswer, cache_config) * BSIZE) + extract_block_offset((unsigned long) EAnswer, cache_config)) - ((16 * BSIZE) + 0);
       ESubmissionAddressOffset = ((extract_index((unsigned long) ESubmission, cache_config) * BSIZE) + extract_block_offset((unsigned long) ESubmission, cache_config)) - ((16 * BSIZE) + 0);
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
