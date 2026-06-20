#include "definitions.h"
void builtin_prefetch(const void *addr);

void reverseSub(){
    for (int i=N-1; i >= 0; i--){
        builtin_prefetch(&A[i-32]);
        result -= A[i];
    }
}
