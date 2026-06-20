//implement your 32-bit ALU
module alu32(out, overflow, zero, negative, A, B, control);
    output [31:0] out;
    output        overflow, zero, negative;
    input  [31:0] A, B;
    input   [2:0] control;

    wire  [30:0] w_carry;
    wire         carryin = control[0];
    wire         carryout, overflow1;

    alu1  a0( out[0],  w_carry[0],  A[0],  B[0],     carryin, control);
    alu1  a1( out[1],  w_carry[1],  A[1],  B[1],  w_carry[0], control);
    alu1  a2( out[2],  w_carry[2],  A[2],  B[2],  w_carry[1], control);
    alu1  a3( out[3],  w_carry[3],  A[3],  B[3],  w_carry[2], control);
    alu1  a4( out[4],  w_carry[4],  A[4],  B[4],  w_carry[3], control);
    alu1  a5( out[5],  w_carry[5],  A[5],  B[5],  w_carry[4], control);
    alu1  a6( out[6],  w_carry[6],  A[6],  B[6],  w_carry[5], control);
    alu1  a7( out[7],  w_carry[7],  A[7],  B[7],  w_carry[6], control);
    alu1  a8( out[8],  w_carry[8],  A[8],  B[8],  w_carry[7], control);
    alu1  a9( out[9],  w_carry[9],  A[9],  B[9],  w_carry[8], control);
    alu1 a10(out[10], w_carry[10], A[10], B[10],  w_carry[9], control);
    alu1 a11(out[11], w_carry[11], A[11], B[11], w_carry[10], control);
    alu1 a12(out[12], w_carry[12], A[12], B[12], w_carry[11], control);
    alu1 a13(out[13], w_carry[13], A[13], B[13], w_carry[12], control);
    alu1 a14(out[14], w_carry[14], A[14], B[14], w_carry[13], control);
    alu1 a15(out[15], w_carry[15], A[15], B[15], w_carry[14], control);
    alu1 a16(out[16], w_carry[16], A[16], B[16], w_carry[15], control);
    alu1 a17(out[17], w_carry[17], A[17], B[17], w_carry[16], control);
    alu1 a18(out[18], w_carry[18], A[18], B[18], w_carry[17], control);
    alu1 a19(out[19], w_carry[19], A[19], B[19], w_carry[18], control);
    alu1 a20(out[20], w_carry[20], A[20], B[20], w_carry[19], control);
    alu1 a21(out[21], w_carry[21], A[21], B[21], w_carry[20], control);
    alu1 a22(out[22], w_carry[22], A[22], B[22], w_carry[21], control);
    alu1 a23(out[23], w_carry[23], A[23], B[23], w_carry[22], control);
    alu1 a24(out[24], w_carry[24], A[24], B[24], w_carry[23], control);
    alu1 a25(out[25], w_carry[25], A[25], B[25], w_carry[24], control);
    alu1 a26(out[26], w_carry[26], A[26], B[26], w_carry[25], control);
    alu1 a27(out[27], w_carry[27], A[27], B[27], w_carry[26], control);
    alu1 a28(out[28], w_carry[28], A[28], B[28], w_carry[27], control);
    alu1 a29(out[29], w_carry[29], A[29], B[29], w_carry[28], control);
    alu1 a30(out[30], w_carry[30], A[30], B[30], w_carry[29], control);
    alu1 a31(out[31],    carryout, A[31], B[31], w_carry[30], control);

    assign zero = out == 32'b0;
    assign negative = out[31];
    xor x1(overflow1, carryout, w_carry[30]);
    mux2 m1 (overflow, 1'b0 , overflow1, control[1]);
endmodule // alu32
