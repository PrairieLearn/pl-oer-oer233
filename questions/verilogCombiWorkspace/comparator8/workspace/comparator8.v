module comparator8(P, Q, A, B);
    output       P, Q;
    input        A, B;

    // 7 bit buses to connect 1-bit modules
    wire   [6:0] p, q;  

    comparator1 (p[7], q[7], A[7], B[7], 1'b1, 1'b1);
    comparator1 (p[6], q[6], A[6], B[6], p[6], q[6]);
    comparator1 (p[5], q[5], A[5], B[5], p[5], q[5]);
    comparator1 (p[4], q[4], A[4], B[4], p[4], q[4]);
    comparator1 (p[3], q[3], A[3], B[3], p[3], q[3]);
    comparator1 (p[2], q[2], A[2], B[2], p[2], q[2]);
    comparator1 (p[1], q[1], A[1], B[1], p[1], q[1]);
    comparator1 (p[0], q[0], B[0], A[0], P, Q);

endmodule // comparator8
