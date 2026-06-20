// arith_machine: execute a series of arithmetic instructions from an instruction cache
//
// except (output) - set to 1 when an unrecognized instruction is to be executed.
// clock  (input)  - the clock signal
// reset  (input)  - set to 1 to set all registers to zero, set to 0 for normal execution.

module new_mips_decode(rd_src, wr_enable, alu_src2, alu_op, jal, except,
opcode, funct);

output       wr_enable, rd_src, jal, except;
output [1:0] alu_src2;
output [2:0] alu_op;
input  [5:0] opcode, funct;

// ******************************************************************************** //
// replace 0 with boolean expression that should be 1 when the instruction is jal //
// ******************************************************************************** //
wire jal = (opcode == `OP_JAL); 

// *********************************************** //
// replace 0s with desired control signals for jal //
// *********************************************** //
wire new_rd_src         = 0;
wire new_wr_enable      = 1;
wire [1:0] new_alu_src2 = 00;
wire [2:0] new_alu_op   = 000;

// Leave the rest of this module alone
wire       given_rd_src, given_wr_enable, given_except;
wire [1:0] given_alu_src2;
wire [2:0] given_alu_op;
mips_decode given(given_rd_src, given_wr_enable, given_alu_src2, given_alu_op, given_except, opcode, funct);

mux2v #(1) rd_src_mux(rd_src, given_rd_src, new_rd_src, jal);
mux2v #(1) wr_enable_mux(wr_enable, given_wr_enable, new_wr_enable, jal);
mux2v #(3) alu_op_mux(alu_op, given_alu_op, new_alu_op, jal);
mux2v #(2) alu_src2_mux(alu_src2, given_alu_src2, new_alu_src2, jal);
assign except = ~jal & given_except;

endmodule // new_mips_decode

module arith_machine(except, clock, reset);
output      except;
input       clock, reset;

// Wires for Control FSM (Program Counter, Instruction Memory, and MIPS instruction Decoder)
wire [31:0] PC, next_PC, inst;

wire [4:0]  rs = inst[25:21], rt = inst[20:16], rd = inst[15:11];
wire [5:0]  opcode = inst[31:26], funct = inst[5:0];

wire        wr_enable, rd_src, jal;
wire [1:0]  alu_src2;
wire [2:0]  alu_op;

// Wires for Arithmetic Machine Datapath
wire [4:0]  w_addr, temp_w_addr;
wire [31:0] Rrs, Rrt, B_data, alu_out, w_data, sextimm, zextimm, temp_next_PC, temp_w_data;
wire        overflow, zero, negative;

// ************************ //
// ADD CIRCUITRY TO ADD JAL //
// ************************ //

wire [31:0] JumpAddr = { temp_next_PC[31:28], inst[25:0], 2'b0 };
mux2v #(32) jal2_mux(next_PC, temp_next_PC, JumpAddr, jal);
// Control FSM and Control signals
register #(32) PC_reg(PC, next_PC, clock, /* enable */1'b1, reset);
alu32 pc_plus4(temp_next_PC, , , , PC, 32'h4, `ALU_ADD);

instruction_memory im (inst, PC[31:2]);

new_mips_decode decode(rd_src, wr_enable, alu_src2, alu_op, jal, except, opcode, funct);

// Arithmetic Machine Datapath

// sign-extended immediate
assign sextimm = { {16{inst[15]}}, inst[15:0] };

// zero-extended immediate
assign zextimm = { {16{1'b0}}, inst[15:0] };

// Register File and ALU
mux2v #(5) rd_mux(temp_w_addr, rd, rt, rd_src);
mux2v #(5) jal1_mux(w_addr, temp_w_addr, 5'd31, jal);
mux2v #(32) jal3_mux(w_data, temp_w_data, temp_next_PC, jal);

regfile rf (Rrs, Rrt,
rs, rt, w_addr, w_data,
wr_enable, clock, reset);

mux3v alu_src2_mux(B_data, Rrt, sextimm, zextimm, alu_src2);

alu32 alu(temp_w_data, overflow, zero, negative, Rrs, B_data, alu_op);

endmodule // arith_machine
