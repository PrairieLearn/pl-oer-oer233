module pipelined_machine(clk, reset);
   input        clk, reset;

   wire [31:0]  PC;
   wire [31:2]  next_PC, PC_plus4, PC_target, PC_plus4_ex, correct_next_PC;
   wire [31:0]  inst;

   wire [31:0]  imm = {{ 16{inst_ex[15]} }, inst_ex[15:0] };  // sign-extended immediate
   wire [4:0]   rs = inst_ex[25:21];
   wire [4:0]   rt = inst_ex[20:16];
   wire [4:0]   rd = inst_ex[15:11];
   wire [5:0]   opcode = inst_ex[31:26];
   wire [5:0]   funct = inst_ex[5:0];

   wire [4:0]   wr_regnum, wr_regnum_mem, wr_regnum_wb;
   wire [2:0]   ALUOp;

   wire         RegWrite, BEQ, ALUSrc, MemRead, MemWrite, MemToReg, RegDst, PCSrc, zero;
   wire         RegWrite_mem, MemRead_mem, MemWrite_mem, MemToReg_mem, RegWrite_wb;
   wire [31:0]  inst_ex, rd1_data, rd2_data, B_data, alu_out_data, load_data, wr_data;
   wire [31:0]  alu_out_data_mem, rd2_data_mem, mux_a_out, mux_b_out, wr_data_wb;
   wire         forwardA, forwardB;
   wire         flush, stall;

   register #(30, 30'h100000) PC_reg(PC[31:2], next_PC[31:2], clk, ~stall, reset);
   assign PC[1:0] = 2'b0;  // bottom bits hard coded to 00
   adder30 next_PC_adder(PC_plus4, PC[31:2], 30'h1);
   adder30 target_PC_adder(PC_target, PC_plus4_ex, imm[29:0]);
   mux2v #(30) branch_mux(next_PC, PC_plus4, PC_target, PCSrc);
   assign PCSrc = BEQ & zero;

   instruction_memory imem (inst, PC[31:2]);

   mips_decode decode(ALUOp, RegWrite, BEQ, ALUSrc, MemRead, MemWrite, MemToReg, RegDst,
                      opcode, funct);

   regfile rf (rd1_data, rd2_data,
               rs, rt, wr_regnum_mem, wr_data,
               RegWrite_mem, clk, reset);

   mux2v #(32) imm_mux(B_data, mux_b_out, imm, ALUSrc);
   alu32 alu(alu_out_data, zero, ALUOp, mux_a_out, B_data);

   data_mem data_memory(load_data, alu_out_data_mem, rd2_data_mem, MemRead_mem, MemWrite_mem, clk, reset);

   mux2v #(32) wb_mux(wr_data, alu_out_data_mem, load_data, MemToReg_mem);
   mux2v #(5) rd_mux(wr_regnum, rt, rd, RegDst);

   // pipeline registers
   register #(30) ex_PC_plus4(PC_plus4_ex, PC_plus4, clk, ~stall, flush);
   register #(32) ex_inst(inst_ex, inst, clk, ~stall, flush);

   register #(1)  mem_RegWrite(RegWrite_mem, RegWrite, clk, 1'b1, reset | stall);
   register #(1)  mem_MemRead(MemRead_mem, MemRead, clk, 1'b1, reset | stall);
   register #(1)  mem_MemWrite(MemWrite_mem, MemWrite, clk, 1'b1, reset | stall);
   register #(1)  mem_MemToReg(MemToReg_mem, MemToReg, clk, 1'b1, reset | stall);
   register       mem_alu_out_data(alu_out_data_mem, alu_out_data, clk, 1'b1, reset | stall);
   register       mem_rd2_data(rd2_data_mem, mux_b_out, clk, 1'b1, reset | stall);
   register #(5)  mem_wr_regnum(wr_regnum_mem, wr_regnum, clk, 1'b1, reset | stall);

   register       wb_wr_data(wr_data_wb, wr_data, clk, 1'b1, reset);
   register #(5)  wb_wr_regnum(wr_regnum_wb, wr_regnum_mem, clk, 1'b1, reset);
   register #(1)  wb_RegWrite(RegWrite_wb, RegWrite_mem, clk, 1'b1, reset);

   // flushes
   assign flush = reset | PCSrc;

   // forwarding muxes
   mux2v mux_a(mux_a_out, rd1_data, alu_out_data_mem, forwardA);
   mux2v mux_b(mux_b_out, rd2_data, alu_out_data_mem, forwardB);

   // forwarding control signals
   assign forwardA = RegWrite_mem & (wr_regnum_mem == rs) & (wr_regnum_mem != 5'd0);
   assign forwardB = RegWrite_mem & (wr_regnum_mem == rt) & (wr_regnum_mem != 5'd0);

   // stalling logic
   assign stall = MemRead_mem & ((wr_regnum_mem == rs) | ((wr_regnum_mem == rt) & RegDst));

endmodule // pipelined_machine
