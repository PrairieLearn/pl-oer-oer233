#include <iostream> // might be useful for debugging
#include <assert.h>

using namespace std;

unsigned char *extractMessage(const unsigned char *message_in, int length) {
    // length must be a multiple of 8
    assert((length % 8) == 0);

    // allocate an array for the output
    unsigned char *message_out = new unsigned char[length];
    for (int i = 0; i < length; i++) {
        message_out[i] = 0;
    }

    // TODO: write your code here
    for (int i = 0; i < length; i++) {
        for (int j = 0; j < 8; j++) {
           message_out[j+(i/8)*8] |= ((message_in[i] >> j) & 1) << (i % 8);
        }
    }

    return message_out;
}