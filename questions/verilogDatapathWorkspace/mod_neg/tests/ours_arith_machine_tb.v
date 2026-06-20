module arith_machine_test;
    reg        clock = 0;
    always #5  clock = !clock;
    reg        reset = 1;
    reg        rd_src = 0, wr_enable = 0, NEG = 0;
    reg [1:0]  alu_src2 = 2'b0;
    reg [2:0]  alu_op = 3'b0;
    reg [15:0] imm16 = 16'h0;
    reg [4:0]  rs = 5'd0, rt = 5'd0, rd = 5'd0;

    integer i;

    reg done = 0; // Use to flag when simulation is done and print the register file contents

    arith_machine am(rs, rt, rd, rd_src, wr_enable, alu_src2, alu_op, imm16, NEG, clock, reset);

    initial begin
        # 3 reset = 0;
            for (i = 1 ; i < 10 ; i = i + 1)
                am.rf.r[i] = 100 + i; // Initialize all registers to arbitrary values
            am.rf.r[20] = 1;
            am.rf.r[21] = -1;
            am.rf.r[22] = 32'h7fffffff;
            am.rf.r[23] = 32'h80000000;
            am.rf.r[24] = 10;


        // try add $10, $1, $2
        # 2 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b010; imm16 = 16'h0; rs = 5'd1; rt = 5'd2; rd = 5'd10;
        // try sub $11, $3, $4
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h0; rs = 5'd3; rt = 5'd4; rd = 5'd11;
        // try or $16, $5, $6
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b101; imm16 = 16'h0; rs = 5'd5; rt = 5'd6; rd = 5'd16;
        // try addi $12, $6, 0xaaa 
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'haaa; rs = 5'd6; rt = 5'd12; rd = 5'd0;
        // try addi $13, $7, 0xaaaa 
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'haaaa; rs = 5'd7; rt = 5'd13; rd = 5'd0;
        // try ori $14, $8, 0xaaa
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b10; alu_op = 3'b101; imm16 = 16'haaa; rs = 5'd8; rt = 5'd14; rd = 5'd0;
        // try ori $15, $9, 0xaaaa 
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b10; alu_op = 3'b101; imm16 = 16'haaaa; rs = 5'd9; rt = 5'd15; rd = 5'd0;
        // try neg $17, $0 to fill a register
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h0; rs = 5'd24; rt = 5'd0; rd = 5'd17; NEG = 1;
        // try neg $18, $20 to fill a register
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h0; rs = 5'd24; rt = 5'd20; rd = 5'd18; NEG = 1;
        // try neg $19, $21 to fill a register
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h0; rs = 5'd24; rt = 5'd21; rd = 5'd19; NEG = 1;
        // try neg $20, $22 to fill a register
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h0; rs = 5'd24; rt = 5'd22; rd = 5'd20; NEG = 1;
        // try neg $21, $23 to fill a register
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h0; rs = 5'd24; rt = 5'd23; rd = 5'd21; NEG = 1;

        # 10 done = 1;
    end

    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clock)
    begin
        if (done === 1'b1)
        begin
            for (i = 10 ; i < 22 ; i = i + 1)
                $display("R[%d]: 0x%x", i, am.rf.r[i]);
            $finish;
        end
    end

endmodule // arith_machine_test

`define ALU_ADD    3'h2
`define ALU_SUB    3'h3
`define ALU_AND    3'h4
`define ALU_OR     3'h5
`define ALU_NOR    3'h6
`define ALU_XOR    3'h7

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

    assign out = (({32{(control == `ALU_AND)}} & (inA & inB)) |
        ({32{(control == `ALU_OR)}} & (inA | inB)) |
        ({32{(control == `ALU_XOR)}} & (inA ^ inB)) |
        ({32{(control == `ALU_NOR)}} & ~(inA | inB)) |
        ({32{(control == `ALU_ADD)}} & (inA + inB)) |
        ({32{(control == `ALU_SUB)}} & (inA - inB)));

endmodule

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
    
    reg signed [31:0] r [0:31];
    integer i;

    always @(reset)
        if (reset == 1'b1)
        begin
            for(i = 0; i <= 31; i = i + 1)
                r[i] <= 0;
        end

    assign A_data = r[A_addr];
    assign B_data = r[B_addr];

    always @(posedge clock)
    begin
        if ((reset == 1'b0) && (wr_enable == 1'b1) && (W_addr != 5'b0))
            r[W_addr] <= W_data;
    end

endmodule // regfile
