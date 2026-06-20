// dffe: D-type flip-flop with enable and parameter-based reset
//
// q      (output) - Current value of flip flop
// d      (input)  - Next value of flip flop
// clk    (input)  - Clock (positive edge-sensitive)
// enable (input)  - Load new value? (yes = 1, no = 0)
// reset  (input)  - Asynchronous reset   (reset =  1)
//
module dffe(q, d, clk, enable, reset);
   output q;
   reg    q;
   input  d;
   input  clk, enable, reset;

   parameter reset_val = 0;
   
   always@(reset)
     if (reset == 1'b1)
       q <= reset_val;

   always@(posedge clk)
     if ((reset == 1'b0) && (enable == 1'b1))
       q <= d;
endmodule // dffe

/// Comparator: Compares two values, A and B
//  eq: 1 if A is equal to B
module comparator(eq, A, B);
  parameter
     width = 2;

  output    eq;
  input     [(width-1):0] A, B;
  assign eq = $signed(A) == $signed(B);
endmodule
