int* mystery(int **x, int *p) {

      int *y = x[*p];  // load, store, or neither?

      return y;
}