module simple_machine_test;

    reg clock = 0;
    always #2 clock = !clock;

    reg reset = 1;
    reg [4:0] rs = 0, rt = 0, rd = 0;
    reg wr_enable = 0;
    reg [2:0] alu_op = 0;

    simple_machine machine(rs, rt, rd, wr_enable, alu_op, clock, reset);

    initial begin
        $dumpfile("simple_machine.vcd");
        $dumpvars(0, simple_machine_test);

        #1 reset = 0;

        // R[3] = R[9] + R[2]
        #4  rs = 5'd9; rt = 5'd2; rd = 5'd3; alu_op = 3'h2; wr_enable = 1;

        // R[8] = R[2] | R[2]
        #4;
        rs = 5'd2; rt = 5'd2; rd = 5'd8; alu_op = 3'h5; wr_enable = 1;
        #4;
        // R[7] = R[5] - R[6]
        rs = 5'd5; rt = 5'd6; rd = 5'd7; alu_op = 3'h3; wr_enable = 1;
        #4;

        // R[12] = R[10] ^ R[11]
        rs = 5'd10; rt = 5'd11; rd = 5'd12; alu_op = 3'h7; wr_enable = 1;
        #4;

        // R[13] = R[10] & R[4]
        rs = 5'd10; rt = 5'd4; rd = 5'd13; alu_op = 3'h4; wr_enable = 1;
        #4;

        // R[6] = ~(R[7] | R[5])
        rs = 5'd7; rt = 5'd5; rd = 5'd6; alu_op = 3'h6; wr_enable = 1;
        #4;

        // Undefined / no-write operation
        rs = 5'd3; rt = 5'd8; rd = 5'd15; alu_op = 3'b000; wr_enable = 0;
        #4;

        $finish;
    end

    initial begin
        $display("time, rs, rt, rd, wr_enable, alu_op");
        $monitor("time=%d, rs=%d, rt=%d, rd=%d, wr_enable=%d, alu_op=%d",
                $time, rs, rt, rd, wr_enable, alu_op);
    end

endmodule