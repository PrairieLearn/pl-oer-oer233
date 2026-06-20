module arith_machine_test;
    /* Make a regular pulsing clock. */
    reg       clock = 0;
    always #5 clock = !clock;
    integer   i;

    reg       reset = 1, done = 0;
    wire      except;

    arith_machine am(except, clock, reset);
    
    initial begin
        # 3
            reset = 0;

        # 200
            done = 1;
    end
    
    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clock)
    begin
        if ((done === 1'b1) | (except === 1'b1))
        begin
            for (i = 6 ; i < 12 ; i = i + 1)
                $display("%d: 0x%x", i, am.rf.r[i]);
            $display("%d: 0x%x", 31, am.rf.r[31]);
            $finish;
        end
    end
endmodule // arith_machine_test
