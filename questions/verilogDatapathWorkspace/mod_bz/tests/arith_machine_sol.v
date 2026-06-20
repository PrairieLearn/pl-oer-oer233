// arith_machine: execute a series of arithmetic instructions from an instruction cache
//
// except (output) - set to 1 when an unrecognized instruction is to be executed.
// clock  (input)  - the clock signal
// reset  (input)  - set to 1 to set all registers to zero, set to 0 for normal execution.

module new_mips_decode(rd_src, wr_enable, alu_src2, alu_op, branch, zero, negative, except,
                   opcode, funct);

   output       wr_enable, rd_src, branch, except;
   output [1:0] alu_src2;
   output [2:0] alu_op;
   input        zero, negative;
   input  [5:0] opcode, funct;

   // replace 0 with boolean expression that should be 1 when the instruction is blez or bgtz
   wire blez = (opcode == `OP_BLEZ); 
   wire bgtz = (opcode == `OP_BGTZ);

   // control signals for blez and bgtz
   wire new_rd_src         = 0;
   wire new_wr_enable      = 0;
   wire [1:0] new_alu_src2 = 11;
   wire [2:0] new_alu_op   = 010;
   // replace 0 below with boolean expression that should be 1 when the branch should be taken and 0 when it shouldn't be
   // Hint: should be a function of blez, bgtz, negative, and zero 
   assign branch           = blez & negative | blez & zero | bgtz & ~negative & ~zero;

   wire       given_rd_src, given_wr_enable, given_except;
   wire [1:0] given_alu_src2;
   wire [2:0] given_alu_op;
   mips_decode given(given_rd_src, given_wr_enable, given_alu_src2, given_alu_op, given_except, opcode, funct);

   mux2v #(1) rd_src_mux(rd_src, given_rd_src, new_rd_src, blez | bgtz);
   mux2v #(1) wr_enable_mux(wr_enable, given_wr_enable, new_wr_enable, blez | bgtz);
   mux2v #(3) alu_op_mux(alu_op, given_alu_op, new_alu_op, blez | bgtz);
   mux2v #(2) alu_src2_mux(alu_src2, given_alu_src2, new_alu_src2, blez | bgtz);
   assign except = ~blez & ~bgtz & given_except;
   
endmodule // mips_decode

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
    wire        rd_src, branch;
    wire [1:0]  alu_src2;
    wire [2:0]  alu_op;

    // Wires for Arithmetic Machine Datapath
    wire [4:0]  w_addr;
    wire [31:0] Rrs, Rrt, B_data, alu_out, shift_out;
    wire [31:0] w_data;
    wire        overflow, zero, negative;
    wire [31:0] sextimm, zextimm;

    // ******************************* //
    // ADD CIRCUITRY TO ADD BRANCHADDR //
    // ******************************* //
    wire [31:0] BranchAddr = { {14{inst[15]}}, inst[15:0], 2'b0 };
    wire [31:0] pc_plus4_wire, branch_PC;

    alu32 branch_addr(branch_PC, , , , pc_plus4_wire, BranchAddr, `ALU_ADD);
    mux2v #(32) add_branch(next_PC, pc_plus4_wire, branch_PC, branch);

    // Control FSM and Control signals
    register #(32) PC_reg(PC, next_PC, clock, /* enable */1'b1, reset);
    alu32 pc_plus4(pc_plus4_wire, , , , PC, 32'h4, `ALU_ADD);


    instruction_memory im (inst, PC[31:2]);

    new_mips_decode decode(rd_src, wr_enable, alu_src2, alu_op, branch, zero, negative, except, opcode, funct);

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

    //*******************//
    // MODIFY THIS MUX!! //
    //*******************//
    mux4v alu_src2_mux(B_data, Rrt, sextimm, zextimm, 32'b0, alu_src2);

    alu32 alu(w_data, overflow, zero, negative, Rrs, B_data, alu_op);

endmodule // arith_machine
