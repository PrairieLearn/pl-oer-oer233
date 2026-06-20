module alu32_test;

  reg [31:0] A = 0, B = 0;
  reg [2:0] control = 2;

  wire [31:0] out;
  wire overflow, zero, negative;
  alu32 a (out, overflow, zero, negative, A, B, control);
  
   initial begin
     
      //Testing basic operations 
      # 1 control = 3'd2; A = 32'h22222222; B = 32'h11111111; //add
      # 1 control = 3'd3; A = 32'h22222222; B = 32'h11111111; //sub
      # 1 control = 3'd4; A = 32'hF0CA9653; B = 32'h12345678; //and
      # 1 control = 3'd5; A = 32'hF0CA9653; B = 32'hFEDCBA98; //or
      # 1 control = 3'd6; A = 32'hF0CA9653; B = 32'h12345678; //nor
      # 1 control = 3'd7; A = 32'hF0CA9653; B = 32'hFEDCBA98; //xor
      # 1 control = 3'd2; A = 32'h7FFFFFFF; B = 32'h00000001; //overflow1
      # 1 control = 3'd3; A = 32'h80000000; B = 32'h00000001; //overflow2
      # 1 control = 3'd2; A = 32'hFFFFFFFF; B = 32'hFFFFFFFF; //negative

      //Testing overflow
      //Testing negative
      //Testing zero
      # 1 $finish;
   end

   initial
     $monitor("alu32: A = 0x%x B = 0x%x control = %b out = 0x%x overflow = %b zero = %b negative = %b",
              A, B, control, out, overflow, zero, negative);

endmodule // test

// output = A (when control == 0) or B (when control == 1)
module mux2(out, A, B, control);
    output out;
    input  A, B;
    input  control;
    wire   wA, wB, not_control;
         
    not n1(not_control, control);
    and a1(wA, A, not_control);
    and a2(wB, B, control);
    or  o1(out, wA, wB);
endmodule // mux2

// output = A (when control == 00) or B (when control == 01) or
//          C (when control == 10) or D (when control == 11)
module mux4(out, A, B, C, D, control);
    output      out;
    input       A, B, C, D;
    input [1:0] control;
    wire        wAB, wCD;

    mux2 m1 (wAB, A, B, control[0]);
    mux2 m2 (wCD, C, D, control[0]);
    mux2 m3 (out, wAB, wCD, control[1]);
endmodule // mux4

// 00 - AND, 01 - OR, 10 - NOR, 11 - XOR
module logicunit(out, A, B, control);
    output      out;
    input       A, B;
    input [1:0] control;
    wire        w00, w01, w10, w11;

    and  a0(w00, A, B);
    or   o0(w01, A, B);
    not  n0(w10, w01);
    xor  x0(w11, A, B);
    
    mux4 m0(out, w00, w01, w10, w11, control);
endmodule // logicunit

module full_adder(sum, cout, a, b, cin);
    output sum, cout;
    input  a, b, cin;
    wire   partial_s, partial_c1, partial_c2;

    xor x0(partial_s, a, b);
    xor x1(sum, partial_s, cin);
    and a0(partial_c1, a, b);
    and a1(partial_c2, partial_s, cin);
    or  o1(cout, partial_c1, partial_c2);
endmodule // full_adder

`define ALU_ADD    3'h2
`define ALU_SUB    3'h3
`define ALU_AND    3'h4
`define ALU_OR     3'h5
`define ALU_NOR    3'h6
`define ALU_XOR    3'h7

// 0xx -> arithmetic, 1xx -> logic
module alu1(out, carryout, A, B, carryin, control);
    output      out, carryout;
    input       A, B, carryin;
    input [2:0] control;

    wire        subB, wadder, wlogic;

    xor  x0(subB, B, control[0]);
    full_adder fa0(wadder, carryout, A, subB, carryin);
    logicunit l0(wlogic, A, B, control[1:0]);
    mux2 m0(out, wadder, wlogic, control[2]);

endmodule // alu1
