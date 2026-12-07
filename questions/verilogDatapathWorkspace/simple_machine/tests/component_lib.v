////
//// mips_ALU: Performs all arithmetic and logical operations
////
//// out (output) - Final result
//// inA (input)  - Operand modified by the operation
//// inB (input)  - Operand used (in arithmetic ops) to modify inA
//// control (input) - Selects which operation is to be performed
////
module alu32(out, inA, inB, control);
    output [31:0] out;
    input  [31:0] inA, inB;
    input  [2:0]  control;

    assign out = (({32{(control == 3'h4)}} & (inA & inB)) |
        ({32{(control == 3'h5)}} & (inA | inB)) |
        ({32{(control == 3'h7)}} & (inA ^ inB)) |
        ({32{(control == 3'h6)}} & ~(inA | inB)) |
        ({32{(control == 3'h2)}} & (inA + inB)) |
        ({32{(control == 3'h3)}} & (inA - inB)));

endmodule

// register: A register which may be reset to an arbirary value
//
// q      (output) - Current value of register
// d      (input)  - Next value of register
// clock  (input)  - Clock (positive edge-sensitive)
// enable (input)  - Load new value? (yes = 1, no = 0)
// reset  (input)  - Asynchronous reset    (reset = 1)
//
module register(q, d, clock, enable, reset);

    parameter
        width = 32,
        reset_value = 0;

    output [(width-1):0] q;
    reg    [(width-1):0] q;
    input  [(width-1):0] d;
    input  clock, enable, reset;

    always @(reset)
        if (reset == 1'b1)
            q <= reset_value;

    always @(posedge clock)
        if ((reset == 1'b0) && (enable == 1'b1))
            q <= d;

endmodule // register

////////////////////////////////////////////////////////////////////////
//
// Module: regfile
//
// Description:
//   A behavioral MIPS register file.  R0 is hardwired to zero.
//   Given that you won't write behavioral code, don't worry if you don't
//   understand how this works;  We have to use behavioral code (as 
//   opposed to the structural code you are writing), because of the 
//   latching by the the register file.
//
module regfile (A_data, B_data,
                A_addr, B_addr, W_addr, W_data, 
                wr_enable, clock, reset);

    output [31:0] A_data, B_data;
    input   [4:0] A_addr, B_addr, W_addr;
    input  [31:0] W_data;
    input         wr_enable, clock, reset;

    wire d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15;
    wire d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31;
    wire [31:0] R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15;
    wire [31:0] R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31;

    dec32v decoder(d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, 
            d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, W_addr, wr_enable);
    
    register #(,32'h100) r0(R0, W_data, clock, d0, reset);
    register #(,32'h101) r1(R1, W_data, clock, d1, reset);
    register #(,32'h102) r2(R2, W_data, clock, d2, reset);
    register #(,32'h103) r3(R3, W_data, clock, d3, reset);
    register #(,32'h104) r4(R4, W_data, clock, d4, reset);
    register #(,32'h105) r5(R5, W_data, clock, d5, reset);
    register #(,32'h106) r6(R6, W_data, clock, d6, reset);
    register #(,32'h107) r7(R7, W_data, clock, d7, reset);
    register #(,32'h108) r8(R8, W_data, clock, d8, reset);
    register #(,32'h109) r9(R9, W_data, clock, d9, reset);
    register #(,32'h110) r10(R10, W_data, clock, d10, reset);
    register #(,32'h111) r11(R11, W_data, clock, d11, reset);
    register #(,32'h112) r12(R12, W_data, clock, d12, reset);
    register #(,32'h113) r13(R13, W_data, clock, d13, reset);
    register #(,32'h114) r14(R14, W_data, clock, d14, reset);
    register #(,32'h115) r15(R15, W_data, clock, d15, reset);
    register #(,32'h116) r16(R16, W_data, clock, d16, reset);
    register #(,32'h117) r17(R17, W_data, clock, d17, reset);
    register #(,32'h118) r18(R18, W_data, clock, d18, reset);
    register #(,32'h119) r19(R19, W_data, clock, d19, reset);
    register #(,32'h120) r20(R20, W_data, clock, d20, reset);
    register #(,32'h121) r21(R21, W_data, clock, d21, reset);
    register #(,32'h122) r22(R22, W_data, clock, d22, reset);
    register #(,32'h123) r23(R23, W_data, clock, d23, reset);
    register #(,32'h124) r24(R24, W_data, clock, d24, reset);
    register #(,32'h125) r25(R25, W_data, clock, d25, reset);
    register #(,32'h126) r26(R26, W_data, clock, d26, reset);
    register #(,32'h127) r27(R27, W_data, clock, d27, reset);
    register #(,32'h128) r28(R28, W_data, clock, d28, reset);
    register #(,32'h129) r29(R29, W_data, clock, d29, reset);
    register #(,32'h130) r30(R30, W_data, clock, d30, reset);
    register #(,32'h131) r31(R31, W_data, clock, d31, reset);

    mux32v amux(A_data, R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, 
            R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31, A_addr);
    mux32v bmux(B_data, R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, 
            R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31, B_addr);

endmodule // regfile

module mux2v(out, A, B, sel);

    parameter
        width = 32;
    
    output [width-1:0] out;
    input  [width-1:0] A, B;
    input              sel;

    wire [width-1:0] temp1 = ({width{(!sel)}} & A);
    wire [width-1:0] temp2 = ({width{(sel)}} & B);
    assign out = temp1 | temp2;

endmodule // mux2v

module mux3v(out, A, B, C, sel);

    parameter
        width = 32;
    
    output [width-1:0] out;
    input  [width-1:0] A, B, C;
    input  [1:0]       sel;
    wire   [width-1:0] wAB;
    
    mux2v #(width) mAB (wAB, A, B, sel[0]);
    mux2v #(width) mfinal (out, wAB, C, sel[1]);

endmodule // mux3v

module mux4v(out, A, B, C, D, sel);

    parameter
        width = 32;
    
    output [width-1:0] out;
    input  [width-1:0] A, B, C, D;
    input  [1:0]       sel;
    wire   [width-1:0] wAB, wCD;
    
    mux2v #(width) mAB (wAB, A, B, sel[0]);
    mux2v #(width) mCD (wCD, C, D, sel[0]);
    mux2v #(width) mfinal (out, wAB, wCD, sel[1]);

endmodule // mux4v

module mux16v(out, A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, sel);

    parameter
        width = 32;
    
    output [width-1:0] out;
    input  [width-1:0] A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P;
    input  [3:0]       sel;

    wire [width-1:0]   wAB, wCD, wEF, wGH, wIJ, wKL, wMN, wOP;
    wire [width-1:0]   wABCD, wEFGH, wIJKL, wMNOP;
    wire [width-1:0]   wABCDEFGH, wIJKLMNOP;
    
    mux2v #(width)  mAB (wAB, A, B, sel[0]);
    mux2v #(width)  mCD (wCD, C, D, sel[0]);
    mux2v #(width)  mEF (wEF, E, F, sel[0]);
    mux2v #(width)  mGH (wGH, G, H, sel[0]);
    mux2v #(width)  mIJ (wIJ, I, J, sel[0]);
    mux2v #(width)  mKL (wKL, K, L, sel[0]);
    mux2v #(width)  mMN (wMN, M, N, sel[0]);
    mux2v #(width)  mOP (wOP, O, P, sel[0]);

    mux2v #(width)  mABCD (wABCD, wAB, wCD, sel[1]);
    mux2v #(width)  mEFGH (wEFGH, wEF, wGH, sel[1]);
    mux2v #(width)  mIJKL (wIJKL, wIJ, wKL, sel[1]);
    mux2v #(width)  mMNOP (wMNOP, wMN, wOP, sel[1]);

    mux2v #(width)  mABCDEFGH (wABCDEFGH, wABCD, wEFGH, sel[2]);
    mux2v #(width)  mIJKLMNOP (wIJKLMNOP, wIJKL, wMNOP, sel[2]);
    
    mux2v #(width)  mfinal (out, wABCDEFGH, wIJKLMNOP, sel[3]);

endmodule // mux16v

module mux32v(out, a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p, 
              A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, sel);

    parameter
        width = 32;
    
    output [width-1:0] out;
    input  [width-1:0] a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p;
    input  [width-1:0] A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P;
    input  [4:0]       sel;
    wire   [width-1:0] wUPPER, wlower;

    mux16v #(width) m0(wlower, a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p, sel[3:0]);
    mux16v #(width) m1(wUPPER, A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, sel[3:0]);
    mux2v  #(width) mfinal (out, wlower, wUPPER, sel[4]);
   
endmodule // mux32v

module dec2v(out0, out1, A, EN);

    output out0, out1;
    input  A;
    input  EN;

    assign out0 = ~A & EN;
    assign out1 = A & EN;

endmodule // dec2v

module dec4v(out0, out1, out2, out3, A, EN);

    output out0, out1, out2, out3;
    input  [1:0] A;
    input  EN;

    dec2v d0(out0, out1, A[0], ~A[1] & EN);
    dec2v d1(out2, out3, A[0], A[1] & EN);

endmodule // dec4v

module dec8v(out0, out1, out2, out3, out4, out5, out6, out7, A, EN);

    output out0, out1, out2, out3, out4, out5, out6, out7;
    input  [2:0] A;
    input  EN;

    dec4v d0(out0, out1, out2, out3, A[1:0], ~A[2] & EN);
    dec4v d1(out4, out5, out6, out7, A[1:0], A[2] & EN);

endmodule // dec8v

module dec16v(out0, out1, out2, out3, out4, out5, out6, out7, out8, out9, out10, out11, out12, out13, out14, out15, A, EN);

    output out0, out1, out2, out3, out4, out5, out6, out7, out8, out9, out10, out11, out12, out13, out14, out15;
    input  [3:0] A;
    input  EN;

    dec8v d0(out0, out1, out2, out3, out4, out5, out6, out7, A[2:0], ~A[3] & EN);
    dec8v d1(out8, out9, out10, out11, out12, out13, out14, out15, A[2:0], A[3] & EN);

endmodule // dec16v

module dec32v(out0, out1, out2, out3, out4, out5, out6, out7, out8, out9, out10, out11, out12, out13, out14, out15, 
            out16, out17, out18, out19, out20, out21, out22, out23, out24, out25, out26, out27, out28, out29, out30, out31, A, EN);

    output out0, out1, out2, out3, out4, out5, out6, out7, out8, out9, out10, out11, out12, out13, out14, out15;
    output out16, out17, out18, out19, out20, out21, out22, out23, out24, out25, out26, out27, out28, out29, out30, out31;
    input  [4:0] A;
    input  EN;

    dec16v d0(out0, out1, out2, out3, out4, out5, out6, out7, out8, out9, out10, out11, out12, out13, out14, out15, A[3:0], ~A[4] & EN);
    dec16v d1(out16, out17, out18, out19, out20, out21, out22, out23, out24, out25, out26, out27, out28, out29, out30, out31, A[3:0], A[4] & EN);

endmodule // dec32v