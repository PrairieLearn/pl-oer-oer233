// full_machine: execute a series of MIPS instructions from an instruction cache
//
// except (output) - set to 1 when an unrecognized instruction is to be executed.
// clock   (input) - the clock signal
// reset   (input) - set to 1 to set all registers to zero, set to 0 for normal execution.

module full_machine(except, clock, reset);
    output      except;
    input       clock, reset;

    wire [31:0] inst;  
    wire [31:0] PC;  
    wire [31:0] nextPC;

    wire rd_src, writeenable, mem_read, word_we, byte_we, byte_load, slt, lui, addm;
    wire [1:0] alu_src2;
    wire [2:0] alu_op;
    wire [1:0] control_type;
    
    wire [31:0] A_data, B_data;
    wire [31:0] W_data;
    wire [4:0] W_addr;
    wire [31:0] ALU_A, ALU_B;
    wire [31:0] ALU_out;
    wire overflow, zero, negative;
    wire [31:0] alu_src2_out;
    
    wire [31:0] sign_extended = {{16{inst[15]}}, inst[15:0]};
    wire [31:0] zero_extended = {{16{1'b0}}, inst[15:0]};
    wire [31:0] branch_offset = sign_extended[29:0] << 2;
    
    wire [31:0] fall_through;
    wire [31:0] branch_offset_address;
    wire [31:0] jump_direct;
    wire [31:0] jump_register;

    wire [31:0] lui_out;
    wire [31:0] mem_read_out;
    wire [31:0] byte_load_out;
    wire [31:0] slt_out;
    wire [7:0] data_byte_mux_out;

    wire slt_value = (negative & ~overflow) | (~negative & overflow);

    wire [31:0] data_out;

    wire [31:0] addm_sum;

    // DO NOT comment out or rename this module
    // or the test bench will break
    register #(32) PC_reg(PC, nextPC, clock, 1'b1, reset);

    // DO NOT comment out or rename this module
    // or the test bench will break
    instruction_memory im(inst, PC[31:2]);

    // DO NOT comment out or rename this module
    // or the test bench will break
    mux2v #(5) mux2(W_addr, inst[15:11], inst[20:16], rd_src);
    regfile rf (A_data, B_data, inst[25:21], inst[20:16], W_addr, W_data, writeenable, clock, reset);

    // Decoder 
    mips_decode dc(alu_op, writeenable, rd_src, alu_src2, except, control_type, mem_read, word_we, byte_we, byte_load, slt, lui, addm, inst[31:26], inst[5:0], zero);
   
    // Main ALU
    mux3v alu_src2_mux(alu_src2_out, B_data, sign_extended, zero_extended, alu_src2);
    assign ALU_A = A_data;
    alu32 alu(ALU_out, overflow, zero, negative, ALU_A, ALU_B, alu_op);

    // nextPC mux and inputs
    mux4v #(32) nextPC_mux(nextPC, fall_through, branch_offset_address, jump_direct, jump_register, control_type);
    alu32 pcplus4(fall_through, , , , PC, 32'h4, `ALU_ADD);
    alu32 branch_offset_ALU(branch_offset_address, , , , fall_through, branch_offset, `ALU_ADD);
    assign jump_direct = {fall_through[31:28], inst[25:0], 2'b0};
    assign jump_register = A_data;

    // Data memory
    data_mem data_memory(data_out, ALU_out, B_data, word_we, byte_we, clock, reset);
    mux4v #(8) data_byte_mux(data_byte_mux_out, data_out[7:0], data_out[15:8], data_out[23:16], data_out[31:24], ALU_out[1:0]);

    // Muxes from ALU/data memory output to register input
    mux2v #(32) lui_mux(lui_out, mem_read_out, {inst[15:0], 16'b0}, lui);
    mux2v #(32) mem_read_mux(mem_read_out, slt_out, byte_load_out, mem_read);
    mux2v #(32) slt_mux(slt_out, ALU_out, {31'b0, slt_value}, slt);
    mux2v #(32) byte_load_mux(byte_load_out, data_out, {24'b0, data_byte_mux_out}, byte_load);

    // addm datapath
    mux2v #(32) addm_ALU_B_mux(ALU_B, alu_src2_out, 32'b0, addm);
    alu32 addm_sum_ALU(addm_sum, , , , mem_read_out, B_data, `ALU_ADD);
    mux2v #(32) addm_out_mux(W_data, lui_out, addm_sum, addm);

endmodule // full_machine