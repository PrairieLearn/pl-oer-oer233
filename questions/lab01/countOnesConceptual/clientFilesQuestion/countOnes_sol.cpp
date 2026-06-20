unsigned countOnes(unsigned input) {
  const unsigned mask1  = 0x55555555; // for 1-bit counters
  const unsigned mask2  = 0x33333333; // for 2-bit counters
  const unsigned mask4  = 0x0f0f0f0f; // for 4-bit counters
  const unsigned mask8  = 0x00ff00ff; // for 8-bit counters
  const unsigned mask16 = 0x0000ffff; // for 16-bit counters

  // (input & mask1) extracts the odd 1-bit counters, and
  // ((input >>1 ) & mask1) extracts and aligns the even 1-bit counters
  input = (input & mask1) + ((input >> 1) & mask1);

  // Repeat for 2, 4, 8 and 16-bit counters ...
  input = (input & mask2) + ((input >> 2) & mask2);
  input = (input & mask4) + ((input >> 4) & mask4);
  input = (input & mask8) + ((input >> 8) & mask8);
  input = (input & mask16) + ((input >> 16) & mask16);

  return input;
}
