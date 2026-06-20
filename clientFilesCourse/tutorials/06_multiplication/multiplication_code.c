// Example C code for the multiplication algorithm
// short are 16 bits
// int are 32 bits

int shift_add_multiply(unsigned short X, unsigned short Y) {
   unsigned int A = (unsigned int) X;  // zero-extend A to 2*16 bits
   unsigned short B = Y;               // 16 bit B
   unsigned int P = 0;                 // 32 bit product P

   while (B != 0) {        // Stop when B == 0
      if ((B & 1) == 1) {  // Mask B to see only the least-significant bit
         P = P + A;        // Add product to P
                           // P+ = P + A, the state of P after the clock edge will become P + A from before the clock edge
      }
      B = B >> 1;          // Shift B to the right; B+ = B >> 1
      A = A << 1;          // Shift A to the left; A+ = A << 1
   }
   return P;
}