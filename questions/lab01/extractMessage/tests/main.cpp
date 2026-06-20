#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <fcntl.h>

extern unsigned char *extractMessage(const unsigned char *message_in, int length);

int main(int argc, char *argv[]) {
    int n;
 
    scanf("%d", &n);

    unsigned int *arr = new unsigned int[n];
    unsigned char *input = new unsigned char[n];

    for (int i = 0; i < n; i++) {
      scanf("%d", &arr[i]);
      input[i] = (char)arr[i];
    }

    unsigned char *output = extractMessage(input, n);

    int realStdoutNo = dup(STDOUT_FILENO);
    FILE *realStdout = fdopen(realStdoutNo, "w");
    
    int devNull = open("/dev/null", O_WRONLY);
    dup2(devNull, STDOUT_FILENO);
    dup2(devNull, STDERR_FILENO);


    fprintf(realStdout, "[%d", output[0]);
    for (int i = 1; i < n; i++)
      fprintf(realStdout, ", %d", output[i]);
    fprintf(realStdout, "]\n");
    return 0;
}
