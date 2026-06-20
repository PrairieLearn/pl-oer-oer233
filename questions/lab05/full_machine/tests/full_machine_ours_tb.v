module full_machine_test;
    /* Make a regular pulsing clock. */
    reg       clk = 0;
    always #5 clk = !clk;
    integer     i;

    reg 		reset = 1, done = 0;
    wire         except;

    full_machine fm(except, clk, reset);
    
    initial begin
        # 3
            reset = 0;
            fm.rf.r[2] = 32'hff;
            fm.rf.r[3] = 32'h1;
            fm.rf.r[4] = 32'h55;
            fm.rf.r[5] = 32'haa;
            fm.rf.r[6] = 32'h10010000;
            fm.rf.r[7] = 32'h7fffffff;
            fm.rf.r[8] = 32'h80000000;
            fm.rf.r[9] = 32'h400008;

        # 640
            done = 1;
    end
   
    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clk)
    begin
        if ((done === 1'b1) | (except === 1'b1) | (fm.im.data === 32'b0))
        begin
            for (i = 0 ; i < 32 ; i = i + 1)
                $display("0x%x", fm.rf.r[i]);
            $finish;
        end
    end
endmodule // test
