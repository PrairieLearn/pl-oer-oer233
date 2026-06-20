module alu1_test;

   // if you consider the [c, b, a] to be a 3 bit number, the following code
   // repeatedly counts from 0 to 7, changing every time unit.  This is useful
   // because you can quickly see how the output varies for each combination
   // of data inputs for each control input.
   reg A = 0;
   always #4 A = !A;
   reg B = 0;
   always #2 B = !B;
   reg C = 0;
   always #1 C = !C;
   
   reg [2:0] control = 3'd0;
   
   initial begin
      
      # 8 control = 3'd2;
      # 8 control = 3'd3;
      # 8 control = 3'd4;
      # 8 control = 3'd5;
      # 8 control = 3'd6;
      # 8 control = 3'd7;
      # 7 $finish;
   end

   initial
       $monitor("alu1: A = %b B = %b carryin = %b control = %b out = %b carryout = %b", A, B, C, control, out, carryout);
 
   wire out, carryout;
   alu1 a (out, carryout, A, B, C, control);	
   
endmodule // alu1_test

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
