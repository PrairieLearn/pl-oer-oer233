module simple_machine_test;
    reg clock = 0;
    always #2 clock = !clock;

    reg reset = 1;
    reg [4:0]  rs = 5'd0, rt = 5'd0, rd = 5'd0;

    reg wr_enable = 0;
    reg [2:0]  alu_op = 3'b000;

    simple_machine machine(rs, rt, rd, wr_enable, alu_op, clock, reset);

    initial begin
        $dumpfile("simple_machine.vcd");
        $dumpvars(0, simple_machine_test);

        #1 reset = 0;

        // try R[3] = R[9] + R[2]
        # 4 wr_enable = 1; alu_op = 3'b010; rs = 5'd9; rt = 5'd2; rd = 5'd3;
        // Add more test here

        #100 $finish;
    end
    initial begin
        $monitor("time=%d, rs=%d, rt=%d, rd=%d, wr_enable=%b, alu_control=%b, alu_out=%x, reset=%b",
                $time, rs, rt, rd, wr_enable, alu_op, machine.alu_out, reset);
    end

endmodule