module test;
   /* Make a regular pulsing clock. */
   reg       clk = 0;
   always #1 clk = !clk;
   integer     i;
   wire [31:0] out;
   
   reg 		reset = 1, done = 0;

   pipelined_adding_machine pam(out, clk, reset);
   
   initial begin
      # 12 reset = 0;
      # 35 reset = 1;
      # 5 done = 1;
      $finish;
   end
   
  initial
     $monitor("time=%t reset=%d index=%h out=%h",
              $time, reset, pam.index, out);
   
endmodule // test
