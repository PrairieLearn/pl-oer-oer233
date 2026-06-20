module test;
   /* Make a regular pulsing clock. */
   reg       clk = 0;
   always #5 clk = !clk;
   integer   i;

   reg       reset = 1, done = 0;

   machine m(clk, reset);

   initial begin
      # 7 reset = 0;
      # 640 done = 1;
   end

   // periodically check for the end of simulation.  When it happens
   // dump the register file contents.
   always @(negedge clk)
     begin
        if (done === 1'b1)
        begin
           for (i = 0 ; i < 32 ; i = i + 1)
              $display("0x%x", m.rf.r[i]);
           $finish;
        end
     end
endmodule // test
