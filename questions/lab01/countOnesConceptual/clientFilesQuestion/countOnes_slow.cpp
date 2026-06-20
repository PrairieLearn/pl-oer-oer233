unsigned countOnesDumb(unsigned input) {
  int i, count;
  count = 0;
  for (i = 0; i < 8 * sizeof(unsigned); i++) {
    if ((input & 1) != 0) {
        count++; 
    }
    input = input >> 1;
  }
  return count;
}