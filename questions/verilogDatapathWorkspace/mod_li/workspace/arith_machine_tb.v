module arith_machine_test;
    reg        clock = 0;
    always #5  clock = !clock;
    reg        reset = 1;
    reg        rd_src = 0, wr_enable = 0, LI = 0;
    reg [1:0]  alu_src2 = 2'b0;
    reg [2:0]  alu_op = 3'b0;
    reg [15:0] imm16 = 16'h0;
    reg [4:0]  rs = 5'd0, rt = 5'd0, rd = 5'd0;

    integer i;

    reg done = 0; // Use to flag when simulation is done and print the register file contents

    arith_machine am(rs, rt, rd, rd_src, wr_enable, alu_src2, alu_op, imm16, LI, clock, reset);

    initial begin
        $dumpfile("arith_machine.vcd");
        $dumpvars(0, arith_machine_test);
        for (i = 0 ; i < 32 ; i = i + 1)
            $dumpvars(1, am.rf.r[i]); // dump all register values

        # 3 reset = 0;
        for (i = 1 ; i < 32 ; i = i + 1)
            am.rf.r[i] = 100 + i; // Initialize all registers to 100 + address
            am.rf.r[20] = 1;                // R[20] = 1
            am.rf.r[21] = -1;               // R[21] = -1
            am.rf.r[22] = 32'h7fffffff;     // R[22] = 0x7fffffff
            am.rf.r[23] = 32'h80000000;     // R[23] = 0x80000000
            am.rf.r[24] = 32'hffffffff;     // R[24] = 0xffffffff


        // try add $10, $1, $2
        # 2 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b010; imm16 = 16'h0; rs = 5'd1; rt = 5'd2; rd = 5'd10;
        // try sub $11, $3, $4
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b011; imm16 = 16'h0; rs = 5'd3; rt = 5'd4; rd = 5'd11;
        // try or $16, $5, $6
        # 10 rd_src = 0; wr_enable = 1; alu_src2 = 2'b00; alu_op = 3'b101; imm16 = 16'h0; rs = 5'd5; rt = 5'd6; rd = 5'd16;
        // try addi $12, $6, 0xaaa 
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'haaa; rs = 5'd6; rt = 5'd12; rd = 5'd0;
        // try addi $13, $7, 0xaaaa 
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'haaaa; rs = 5'd7; rt = 5'd13; rd = 5'd0;
        // try ori $14, $8, 0xaaa
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b10; alu_op = 3'b101; imm16 = 16'haaa; rs = 5'd8; rt = 5'd14; rd = 5'd0;
        // try ori $15, $9, 0xaaaa 
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b10; alu_op = 3'b101; imm16 = 16'haaaa; rs = 5'd9; rt = 5'd15; rd = 5'd0;
        // try li $17, 0x0000
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'h0000; rs = 5'd1; rt = 5'd17; rd = 5'd0; LI = 1;
        // try li $18, 0x0001
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'h0001; rs = 5'd1; rt = 5'd18; rd = 5'd0; 
        // try li $19, 0x7fff
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'h7fff; rs = 5'd1; rt = 5'd19; rd = 5'd0; 
        // try li $20, 0x8000
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'h8000; rs = 5'd1; rt = 5'd20; rd = 5'd0; 
        // try li $21, 0xffff
        # 10 rd_src = 1; wr_enable = 1; alu_src2 = 2'b01; alu_op = 3'b010; imm16 = 16'hffff; rs = 5'd1; rt = 5'd21; rd = 5'd0; 

        # 10 done = 1;
    end

    initial
        $monitor("At time %t, reset = %d rd_src = %b, w_en = %b, alu_src2 = %b, alu_op = %d, ",
                 $time, reset, rd_src, wr_enable, alu_src2, alu_op);
    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clock)
    begin
        if (done == 1'b1)
        begin
            $display ( "Dumping register state: " );
            $display ( "  Register :  hex-value (  dec-value )" );
            for (i = 0 ; i < 32 ; i = i + 1)
                $display ( "%d: 0x%x ( %d )", i, am.rf.r[i], am.rf.r[i]);
            $display ( "Done.  Simulation ending." );
            $finish;
        end
    end

endmodule // arith_machine_test