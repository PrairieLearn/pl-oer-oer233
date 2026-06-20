// arith_machine: execute a series of arithmetic instructions from an instruction cache
//
// except (output) - set to 1 when an unrecognized instruction is to be executed.
// clock  (input)  - the clock signal
// reset  (input)  - set to 1 to set all registers to zero, set to 0 for normal execution.

module arith_machine(except, clock, reset);
    output      except;
    input       clock, reset;

    // Wires for Control FSM (Program Counter, Instruction Memory, and MIPS instruction Decoder)
    wire [31:0] PC, next_PC;
    wire [31:0] inst;

    wire [4:0]  rs = inst[25:21];
    wire [4:0]  rt = inst[20:16];
    wire [4:0]  rd = inst[15:11];
    wire [4:0]  shamt = inst[10:6];
    wire [5:0]  opcode = inst[31:26];
    wire [5:0]  funct = inst[5:0];

    wire        wr_enable;
    wire        rd_src, shift;
    wire [1:0]  alu_src2, shift_op;
    wire [2:0]  alu_op;

    // Wires for Arithmetic Machine Datapath
    wire [4:0]  w_addr;
    wire [31:0] Rrs, Rrt, B_data, alu_out, shift_out;
    wire [31:0] w_data;
    wire        overflow, zero, negative;
    wire [31:0] sextimm, zextimm;

    // Control FSM and Control signals
    register #(32) PC_reg(PC, next_PC, clock, /* enable */1'b1, reset);
    alu32 pc_plus4(next_PC, , , , PC, 32'h4, `ALU_ADD);

    instruction_memory im (inst, PC[31:2]);

    mips_decode decode(rd_src, wr_enable, alu_src2, alu_op, shift_op, shift, except, opcode, funct);

    // Arithmetic Machine Datapath

    // sign-extended immediate
    assign sextimm = { {16{inst[15]}}, inst[15:0] };

    // zero-extended immediate
    assign zextimm = { {16{1'b0}}, inst[15:0] };

    // Register File and ALU
    mux2v #(5) rd_mux(w_addr, rd, rt, rd_src);

    regfile rf (Rrs, Rrt,
                rs, rt, w_addr, w_data,
                wr_enable, clock, reset);

    mux3v alu_src2_mux(B_data, Rrt, sextimm, zextimm, alu_src2);

    alu32 alu(alu_out, overflow, zero, negative, Rrs, B_data, alu_op);

    shift_unit su(shift_out, Rrt, shamt, shift_op);

    mux2v #(32) shift_mux(w_data, alu_out, shift_out, shift);

endmodule // arith_machine
