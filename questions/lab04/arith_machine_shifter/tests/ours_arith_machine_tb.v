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
            am.rf.r[2] = 255;
            am.rf.r[3] = 1;
            am.rf.r[4] = 32'h55;
            am.rf.r[5] = 32'haa;
            am.rf.r[6] = 32'hcafe0233;
            am.rf.r[7] = 32'h01234567;

        # 200
            done = 1;
    end
    
    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clock)
    begin
        if ((done === 1'b1) | (except === 1'b1))
        begin
            for (i = 10 ; i < 30 ; i = i + 1)
                $display("%d: 0x%x", i, am.rf.r[i]);
            $finish;
        end
    end
endmodule // arith_machine_test
