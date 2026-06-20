module test;
   /* Make a regular pulsing clock. */
   reg       clk = 0;
   always #4 clk = !clk;
   integer   i;

   reg       reset = 1, done = 0;

   pipelined_machine pm(clk, reset);
   
   initial begin
      # 7 reset = 0;
      # 300 done = 1;
   end

	 always @(negedge clk)
	   begin
		    #0;
		    if (done === 1'b1)
		      begin
		         for (i = 0 ; i < 32 ; i = i + 1)
 	     		     $display ( "reg=%d\t value=%d", i, pm.rf.r[i]);
             
             for (i = 16384 ; i < 16389 ; i = i + 1)
               $display ( "mem=%d\t value=%d", 32'h10000000 + (i << 2), pm.data_memory.data_seg[i]);

		         $finish;
		      end

	   end
   
endmodule // test
