#include "definitions.h"

void reverseSub() {
    for (int i=N-1; i >= 0; i--) {
        result -= A[i];
    }
}
