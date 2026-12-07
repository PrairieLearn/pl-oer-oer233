module simple_machine(rs, rt, rd, wr_enable, alu_op, clock, reset);
    input        wr_enable;
    input [2:0]  alu_op;
    input [4:0]  rs, rt, rd;
    input        clock, reset;

    wire [31:0]  Rrs, Rrt;
    wire [31:0]  alu_out;

    regfile rf (Rrs, Rrt, rs, rt, rd, alu_out, wr_enable, clock, reset);

    alu32 alu(alu_out, Rrs, Rrt, alu_op);
endmodule // simple_machine
