// mips_decode: a decoder for MIPS arithmetic instructions
//
// alu_op       (output) - control signal to be sent to the ALU
// writeenable  (output) - should a new value be captured by the register file
// rd_src       (output) - should the destination register be rd (0) or rt (1)
// alu_src2     (output) - should the 2nd ALU source be a register (0) or an immediate (1)
// except       (output) - set to 1 when we don't recognize an opdcode & funct combination
// control_type (output) - 00 = fallthrough, 01 = branch_target, 10 = jump_target, 11 = jump_register 
// mem_read     (output) - the register value written is coming from the memory
// word_we      (output) - we're writing a word's worth of data
// byte_we      (output) - we're only writing a byte's worth of data
// byte_load    (output) - we're doing a byte load
// slt          (output) - the instruction is an slt
// lui          (output) - the instruction is a lui
// opcode        (input) - the opcode field from the instruction
// funct         (input) - the function field from the instruction
// zero          (input) - from the ALU
//

module mips_decode(alu_op, writeenable, rd_src, alu_src2, except, control_type,
                   mem_read, word_we, byte_we, byte_load, slt, lui, addm, 
                   opcode, funct, zero);
    output [2:0] alu_op;
    output [1:0] alu_src2;
    output       writeenable, rd_src, except;
    output [1:0] control_type;
    output       mem_read, word_we, byte_we, byte_load, slt, lui, addm;
    input  [5:0] opcode, funct;
    input        zero;

    wire byte_load = (opcode == `OP_LBU);
    wire mem_read = byte_load | (opcode == `OP_LW) | addm_inst;
    wire word_we = (opcode == `OP_SW);
    wire byte_we = (opcode == `OP_SB);
    wire memory = mem_read & ~addm_inst | word_we | byte_we;

    wire bne = (opcode == `OP_BNE);
    wire beq = (opcode == `OP_BEQ);
    wire op0 = (opcode == `OP_OTHER0);
    wire taken_branch = (bne & ~zero) | (beq & zero);
    wire indirect_branch = op0 & (funct == `OP0_JR);
    wire lui = (opcode == `OP_LUI);
    wire slt = (op0 & (funct == `OP0_SLT)) | (opcode == `OP_SLTI);
    wire jump = (opcode == `OP_J);

    wire add_inst = op0 & (funct == `OP0_ADD);
    wire sub_inst = op0 & (funct == `OP0_SUB);
    wire and_inst = op0 & (funct == `OP0_AND);
    wire or_inst  = op0 & (funct == `OP0_OR);
    wire xor_inst = op0 & (funct == `OP0_XOR);
    wire nor_inst = op0 & (funct == `OP0_NOR);
   
    wire addm_inst = op0 & (funct == `OP0_ADDM); 
 
    wire addi_inst = (opcode == `OP_ADDI);
    wire addiu_inst = (opcode == `OP_ADDIU);
    wire andi_inst = (opcode == `OP_ANDI);
    wire ori_inst  = (opcode == `OP_ORI);
    wire xori_inst = (opcode == `OP_XORI);
    wire requires_sub = sub_inst | bne | beq | slt;
    wire requires_add = add_inst | addi_inst | memory | addm_inst;
    wire logic_op = and_inst | or_inst | xor_inst | nor_inst | andi_inst | ori_inst | xori_inst;
    
    assign alu_op[0] = requires_sub | or_inst | xor_inst | ori_inst | xori_inst;
    assign alu_op[1] = requires_add | requires_sub | xor_inst | nor_inst | xori_inst;
    assign alu_op[2] = logic_op;

    wire known_instruction = requires_add | requires_sub | logic_op | lui | indirect_branch | jump;
    assign except = ~known_instruction;
    assign writeenable = logic_op | add_inst | addi_inst | sub_inst | slt | lui | mem_read | addm_inst;
    assign rd_src = addi_inst | andi_inst | ori_inst | xori_inst | mem_read | lui;

    //updates for addiu instruction    
    assign alu_src2[0] = addi_inst | addiu_inst | memory; 
    assign alu_src2[1] = andi_inst | ori_inst | xori_inst;


    assign addm = addm_inst; 
    assign control_type[0] = indirect_branch | taken_branch;
    assign control_type[1] = indirect_branch | jump;

endmodule
