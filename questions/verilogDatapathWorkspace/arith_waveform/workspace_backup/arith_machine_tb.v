module arith_machine_test;
    reg        clock = 0;
    always #5  clock = !clock;
    reg        reset = 1;
    reg        rd_src = 0, wr_enable = 0;
    reg [1:0]  alu_src2 = 2'b0;
    reg [2:0]  alu_op = 3'b0;
    reg [15:0] imm16 = 16'h0;
    reg [4:0]  rs = 5'd0, rt = 5'd0, rd = 5'd0;

    integer i;

    reg done = 0; // Use to flag when simulation is done and print the register file contents

    arith_machine am(rs, rt, rd, rd_src, wr_enable, alu_src2, alu_op, imm16, clock, reset);

    initial begin
        $dumpfile("arith_machine.vcd");
        $dumpvars(0, arith_machine_test);
        for (i = 0 ; i < 32 ; i = i + 1)
            $dumpvars(1, am.rf.r[i]); // dump all register values
        # 3
            reset = 0;
            am.rf.r[2] = 255;
            am.rf.r[3] = 1;
            am.rf.r[4] = 32'h55;
            am.rf.r[5] = 32'haa;

        // try add $10, $2, $3
        # 2 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b010; imm16 = 16'h5000; rs = 5'd2; rt = 5'd3; rd = 5'd10;
        // try sub $11, $2, $3
        # 10 rd_src = 0; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h5800; rs = 5'd2; rt = 5'd3; rd = 5'd11;
        // try and   $12, $2, $4
        # 10 rd_src = 0; alu_src2 = 2'b00; alu_op = 3'b100; imm16 = 16'h6000; rs = 5'd2; rt = 5'd4; rd = 5'd12;
        // try or    $13, $4, $5
        # 10 rd_src = 0; alu_src2 = 2'b00; alu_op = 3'b101; imm16 = 16'h6800; rs = 5'd4; rt = 5'd5; rd = 5'd13;
        // try nor   $14, $0, $0
        # 10 rd_src = 0; alu_src2 = 2'b00; alu_op = 3'b110; imm16 = 16'h7000; rs = 5'd0; rt = 5'd0; rd = 5'd14;
        // try xor   $15, $2, $5
        # 10 rd_src = 0; alu_src2 = 2'b00; alu_op = 3'b111; imm16 = 16'h7800; rs = 5'd2; rt = 5'd5; rd = 5'd15;
        // try addi  $16, $3, -1
        # 10 rd_src = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'hffff; rs = 5'd3; rt = 5'd16; rd = 5'd31;
        // try andi  $17, $4, 0x0f
        # 10 rd_src = 1; alu_src2 = 2'b10; alu_op = 3'b100; imm16 = 16'h0f; rs = 5'd4; rt = 5'd17; rd = 5'd0;
        // try ori   $18, $5, 0xfff0
        # 10 rd_src = 1; alu_src2 = 2'b10; alu_op = 3'b101; imm16 = 16'hfff0; rs = 5'd5; rt = 5'd18; rd = 5'd31;
        // try xori  $19, $2, 0xf0f0
        # 10 rd_src = 1; alu_src2 = 2'b10; alu_op = 3'b101; imm16 = 16'hf0f0; rs = 5'd2; rt = 5'd19; rd = 5'd30;

        # 10 done = 1;
    end

    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clock)
    begin
        if (done === 1'b1)
        begin
            for (i = 1 ; i < 32 ; i = i + 1)
                $display("R[%d]: 0x%x", i, am.rf.r[i]);
            $finish;
        end
    end

endmodule // arith_machine_test

