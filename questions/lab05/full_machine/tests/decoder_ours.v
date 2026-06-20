// 
// Hello! So, the solution for this lab from the sp20 semester is wrong.  To save you the trouble of fixing it (ahem, ahem) I've just copied a correct solution from a student here.
// 
// 






// mips_decode: a decoder for MIPS arithmetic instructions
//
// alu_op       (output) - control signal to be sent to the ALU
// writeenable  (output) - should a new value be captured by the register file
// rd_src       (output) - should the destination register be rd (0) or rt (1)
// alu_src2     (output) - should the 2nd ALU source be a register (0) or an signed immediate (1) or (2) zero immediate
// except       (output) - set to 1 when we don't recognize an opdcode & funct combination
// control_type (output) - 00 = fallthrough, 01 = branch_target, 10 = jump_target, 11 = jump_register
// mem_read     (output) - the register value written is coming from the memory
// word_we      (output) - we're writing a word's worth of data
// byte_we      (output) - we're only writing a byte's worth of data
// byte_load    (output) - we're doing a byte load
// slt          (output) - the instruction is an slt
// lui          (output) - the instruction is a lui
// addm         (output) - the instruction is an addm
// opcode        (input) - the opcode field from the instruction
// funct         (input) - the function field from the instruction
// zero(addi | andi | ori | xori | lw | lbu | sw | sb);          (input) - from the ALU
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
    //from lab4
    wire op_addu = (opcode == `OP_OTHER0) & (funct == `OP0_ADDU);
    wire op_add = (opcode == `OP_OTHER0) & (funct == `OP0_ADD);
    wire op_sub = (opcode == `OP_OTHER0) & (funct == `OP0_SUB);
    wire op_and = (opcode == `OP_OTHER0) & (funct == `OP0_AND);
    wire op_or = (opcode == `OP_OTHER0) & (funct == `OP0_OR);
    wire op_nor = (opcode == `OP_OTHER0) & (funct == `OP0_NOR);
    wire op_xor = (opcode == `OP_OTHER0) & (funct == `OP0_XOR);
    wire op_addiu = (opcode == `OP_ADDIU);
    wire op_addi = (opcode == `OP_ADDI);
    wire op_andi = (opcode == `OP_ANDI);
    wire op_ori = (opcode == `OP_ORI);
    wire op_xori = (opcode == `OP_XORI);

    //bne, beq, j, jr, lui, slt, lw, lbu, sw, sb, addm
    wire op_bne = (opcode == `OP_BNE);
    wire op_beq = (opcode == `OP_BEQ);
    wire op_j = (opcode == `OP_J);
    wire op_jr = (opcode == `OP_OTHER0) & (funct == `OP0_JR);
    wire op_lui = (opcode == `OP_LUI);
    wire op_slt = (opcode == `OP_OTHER0) & (funct == `OP0_SLT);
    wire op_lw = (opcode == `OP_LW);
    wire op_lbu = (opcode == `OP_LBU);
    wire op_sw = (opcode == `OP_SW);
    wire op_sb = (opcode == `OP_SB);
    wire op_addm = (opcode == `OP_OTHER0) & (funct == `OP0_ADDM);

    assign alu_op[0] = (op_sub | op_or | op_xor | op_ori | op_xori | op_slt | op_bne | op_beq);
    assign alu_op[1] = (op_add | op_sub | op_nor | op_xor | op_addi | op_xori | op_slt | op_bne | op_beq | op_lw | op_lbu | op_sw | op_sb | op_addm);
    assign alu_op[2] = (op_nor | op_xor | op_and | op_or | op_xori | op_andi | op_ori);


    assign except = ~(op_addu | op_add | op_sub | op_and | op_or | op_nor | op_xor | op_addiu | op_addi | op_andi | op_ori | op_xori | op_bne | op_beq | op_j | op_jr | op_lui | op_slt | op_lw | op_lbu | op_sw | op_sb | op_addm);
    assign writeenable = ~(except | op_bne | op_beq | op_j | op_jr | op_sb | op_sw);
    assign rd_src = (op_andi | op_ori | op_xori | op_addi | op_addiu | op_lui | op_lw | op_lbu | op_sw | op_sb | op_bne | op_beq);

    assign control_type[1] = op_jr | op_j;
    assign control_type[0] = (op_beq & zero) | (op_bne & ~zero) | op_jr;

    // mem_read, word_we, byte_we, byte_load, slt, lui, addm
    assign mem_read = op_lbu | op_lw | op_addm;
    assign word_we = op_sw;
    assign byte_we = op_sb;
    assign byte_load = op_lbu;
    assign slt = op_slt;
    assign lui = op_lui;
    assign addm = op_addm;

    assign alu_src2[1] = op_andi | op_ori | op_xori; // Zero Extend
    assign alu_src2[0] = op_addiu | op_addi | op_lw | op_lbu | op_sw | op_sb; // Sign Extend


endmodule // mips_decode














// // mips_decode: a decoder for MIPS arithmetic instructions
// //
// // alu_op	   (output) - control signal to be sent to the ALU
// // writeenable  (output) - should a new value be captured by the register file
// // rd_src	   (output) - should the destination register be rd (0) or rt (1)
// // alu_src2	 (output) - should the 2nd ALU source be a register (0) or an immediate (1)
// // except	   (output) - set to 1 when we don't recognize an opdcode & funct combination
// // control_type (output) - 00 = fallthrough, 01 = branch_target, 10 = jump_target, 11 = jump_register 
// // mem_read	 (output) - the register value written is coming from the memory
// // word_we	  (output) - we're writing a word's worth of data
// // byte_we	  (output) - we're only writing a byte's worth of data
// // byte_load	(output) - we're doing a byte load
// // slt		  (output) - the instruction is an slt
// // lui		  (output) - the instruction is a lui
// // addm		 (output) - the instruction is an addm
// // opcode		(input) - the opcode field from the instruction
// // funct		 (input) - the function field from the instruction
// // zero		  (input) - from the ALU
// `define ALU_ADDU	3'h0
// `define ALU_ADD		3'h2
// `define ALU_SUB		3'h3
// `define ALU_AND		3'h4
// `define ALU_OR		3'h5
// `define ALU_NOR		3'h6
// `define ALU_XOR		3'h7

// module mips_decode(alu_op, writeenable, rd_src, alu_src2, except, control_type, mem_read, word_we, byte_we, byte_load, slt, lui, addm, opcode, funct, zero);
// 	output [2:0] alu_op;
// 	output [1:0] alu_src2;
// 	output writeenable, rd_src, except;
// 	output [1:0] control_type;
// 	output mem_read, word_we, byte_we, byte_load, slt, lui, addm;
// 	input [5:0] opcode, funct;
// 	input zero;

// 	assign writeenable = opcode == `OP_OTHER0 & funct >= `OP0_ADD & funct <= `OP0_NOR & funct != `OP0_SUBU | opcode == `OP_ADDI | opcode == `OP_ADDIU | opcode == `OP_ANDI | opcode == `OP_ORI | opcode == `OP_XORI | opcode == `OP_LUI | opcode == `OP_LW | opcode == `OP_LBU | opcode == `OP_OTHER0 & (funct == `OP0_SLT | funct == `OP0_ADDM);

// 	assign rd_src = opcode == `OP_ADDI | opcode == `OP_ADDIU | opcode == `OP_ANDI | opcode == `OP_ORI | opcode == `OP_XORI | opcode == `OP_LUI | opcode == `OP_LW | opcode == `OP_LBU;

// 	assign except = ~(opcode == `OP_OTHER0 & funct >= `OP0_ADD & funct <= `OP0_NOR & funct != `OP0_SUBU | opcode == `OP_ADDI | opcode == `OP_ADDIU | opcode == `OP_ANDI | opcode == `OP_ORI | opcode == `OP_XORI | opcode == `OP_BEQ | opcode == `OP_BNE | opcode == `OP_J | opcode == `OP_LUI | opcode == `OP_LW | opcode == `OP_LBU | opcode == `OP_SW | opcode == `OP_SB | opcode == `OP_OTHER0 & (funct == `OP0_JR | funct == `OP0_SLT | funct == `OP0_ADDM));

// 	assign alu_src2 = (opcode == `OP_OTHER0 & funct >= `OP0_ADD & funct <= `OP0_NOR | opcode == `OP_BEQ | opcode == `OP_BNE | opcode == `OP_J | opcode == `OP_LUI | opcode == `OP_OTHER0 & (funct == `OP0_JR | funct == `OP0_SLT)) ? 2'b00 :
// 	(opcode == `OP_ADDI | opcode == `OP_ADDIU | opcode == `OP_LW | opcode == `OP_LBU | opcode == `OP_SW | opcode == `OP_SB) ? 2'b01 :
// 	(opcode == `OP_ANDI | opcode == `OP_ORI | opcode == `OP_XORI) ? 2'b10 : 2'b11;

// 	assign alu_op = (opcode == `OP_ADDI | opcode == `OP_OTHER0 & (funct == `OP0_ADD | funct == `OP0_ADDM) | opcode == `OP_LW | opcode == `OP_LBU | opcode == `OP_SW | opcode == `OP_SB) ? `ALU_ADD :
// 	(opcode == `OP_ADDIU | opcode == `OP_OTHER0 & funct == `OP0_ADDU) ? `ALU_ADDU :
// 	(opcode == `OP_OTHER0 & (funct == `OP0_SUB | funct == `OP0_SLT) | opcode == `OP_BEQ | opcode == `OP_BNE) ? `ALU_SUB :
// 	(opcode == `OP_ANDI | opcode == `OP_OTHER0 & funct == `OP0_AND) ? `ALU_AND :
// 	(opcode == `OP_ORI | opcode == `OP_OTHER0 & funct == `OP0_OR) ? `ALU_OR :
// 	(opcode == `OP_OTHER0 & funct == `OP0_NOR) ? `ALU_NOR :
// 	(opcode == `OP_XORI | opcode == `OP_OTHER0 & funct == `OP0_XOR) ? `ALU_XOR : `ALU_ADDU;

// 	assign control_type = (opcode == `OP_BEQ) ? (zero ? 2'b01 : 2'b00) :
// 	(opcode == `OP_BNE) ? (zero ? 2'b00 : 2'b01) :
// 	(opcode == `OP_J) ? 2'b10 :
// 	(opcode == `OP_OTHER0 & funct == `OP0_JR) ? 2'b11 : 2'b00;

// 	assign mem_read = opcode == `OP_LW | opcode == `OP_LBU;
// 	assign word_we = opcode == `OP_SW;
// 	assign byte_we = opcode == `OP_SB;
// 	assign byte_load = opcode == `OP_LBU;
// 	assign lui = opcode == `OP_LUI;
// 	assign slt = opcode == `OP_OTHER0 & funct == `OP0_SLT;
// 	assign addm = opcode == `OP_OTHER0 & funct == `OP0_ADDM;
// endmodule // mips_decode




// // mips_decode: a decoder for MIPS arithmetic instructions
// //
// // alu_op       (output) - control signal to be sent to the ALU
// // writeenable  (output) - should a new value be captured by the register file
// // rd_src       (output) - should the destination register be rd (0) or rt (1)
// // alu_src2     (output) - should the 2nd ALU source be a register (0) or an immediate (1)
// // except       (output) - set to 1 when we don't recognize an opdcode & funct combination
// // control_type (output) - 00 = fallthrough, 01 = branch_target, 10 = jump_target, 11 = jump_register 
// // mem_read     (output) - the register value written is coming from the memory
// // word_we      (output) - we're writing a word's worth of data
// // byte_we      (output) - we're only writing a byte's worth of data
// // byte_load    (output) - we're doing a byte load
// // slt          (output) - the instruction is an slt
// // lui          (output) - the instruction is a lui
// // opcode        (input) - the opcode field from the instruction
// // funct         (input) - the function field from the instruction
// // zero          (input) - from the ALU
// //

// module mips_decode(alu_op, writeenable, rd_src, alu_src2, except, control_type,
//                    mem_read, word_we, byte_we, byte_load, slt, lui, addm, 
//                    opcode, funct, zero);
//     output [2:0] alu_op;
//     output [1:0] alu_src2;
//     output       writeenable, rd_src, except;
//     output [1:0] control_type;
//     output       mem_read, word_we, byte_we, byte_load, slt, lui, addm;
//     input  [5:0] opcode, funct;
//     input        zero;

//     wire byte_load = (opcode == `OP_LBU);
//     wire mem_read = byte_load | (opcode == `OP_LW) | addm_inst;
//     wire word_we = (opcode == `OP_SW);
//     wire byte_we = (opcode == `OP_SB);
//     wire memory = mem_read & ~addm_inst | word_we | byte_we;

//     wire bne = (opcode == `OP_BNE);
//     wire beq = (opcode == `OP_BEQ);
//     wire op0 = (opcode == `OP_OTHER0);
//     wire taken_branch = (bne & ~zero) | (beq & zero);
//     wire indirect_branch = op0 & (funct == `OP0_JR);
//     wire lui = (opcode == `OP_LUI);
//     wire slt = (op0 & (funct == `OP0_SLT)) | (opcode == `OP_SLTI);
//     wire jump = (opcode == `OP_J);

//     wire add_inst = op0 & (funct == `OP0_ADD);
//     wire sub_inst = op0 & (funct == `OP0_SUB);
//     wire and_inst = op0 & (funct == `OP0_AND);
//     wire or_inst  = op0 & (funct == `OP0_OR);
//     wire xor_inst = op0 & (funct == `OP0_XOR);
//     wire nor_inst = op0 & (funct == `OP0_NOR);
   
// 	wire addm_inst = op0 & (funct == `OP0_ADDM); 
 
//     wire addi_inst = (opcode == `OP_ADDI);
//     wire addiu_inst = (opcode == `OP_ADDIU);
//     wire andi_inst = (opcode == `OP_ANDI);
//     wire ori_inst  = (opcode == `OP_ORI);
//     wire xori_inst = (opcode == `OP_XORI);
//     wire requires_sub = sub_inst | bne | beq | slt;
//     wire requires_add = add_inst | addi_inst | memory | addm_inst;
//     wire logic_op = and_inst | or_inst | xor_inst | nor_inst | andi_inst | ori_inst | xori_inst;
    
//     assign alu_op[0] = requires_sub | or_inst | xor_inst | ori_inst | xori_inst;
//     assign alu_op[1] = requires_add | requires_sub | xor_inst | nor_inst | xori_inst;
//     assign alu_op[2] = logic_op;

//     wire known_instruction = requires_add | requires_sub | logic_op | lui | indirect_branch | jump;
//     assign except = ~known_instruction;
//     assign writeenable = logic_op | add_inst | addi_inst | sub_inst | slt | lui | mem_read | addm_inst;
//     assign rd_src = addi_inst | andi_inst | ori_inst | xori_inst | memory | lui;

//     //updates for addiu instruction    
//     assign alu_src2[0] = addi_inst | addiu_inst; 
//     assign alu_src2[1] = andi_inst | ori_inst | xori_inst | memory ;


// 	assign addm = addm_inst; 
//     assign control_type[0] = indirect_branch | taken_branch;
//     assign control_type[1] = indirect_branch | jump;

// endmodule
