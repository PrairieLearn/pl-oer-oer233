module decoder_test;
   reg [5:0] opcode, funct;
   reg zero = 0;

   initial begin
     // Lab 4 instructions
          opcode = `OP0_ADD; funct = `OP0_ADD; // exception
      #10 opcode = `OP_OTHER0; funct = `OP0_ADD; // add
      #10 opcode = `OP_ADDI; // addi
      #10 opcode = `OP_OTHER0; funct = `OP0_SUB; // sub
      #10 opcode = `OP0_SUB; funct = `OP0_SUB; // exception
      #10 opcode = `OP_OTHER0; funct = `OP0_AND; // and
      #10 opcode = `OP_ANDI; // and i
      #10 opcode = `OP_OTHER0; funct = `OP0_OR; // or
      #10 opcode = `OP_ORI; // ori
      #10 opcode = `OP0_OR; funct = `OP0_OR; // exception
      #10 opcode = `OP_OTHER0; funct = `OP0_NOR; // nor
      #10 opcode = `OP0_NOR; funct = `OP0_NOR; // exception
      #10 opcode = `OP_OTHER0; funct = `OP0_XOR; // xor
      #10 opcode = `OP0_XOR; funct = `OP0_XOR; // exception
      #10 opcode = `OP_XORI; // xori

      // Lab 5 instructions
      #10 opcode = `OP_BNE; zero = 1; // not taken bne
      #10 opcode = `OP_BNE; zero = 0; // taken bne
      #10 opcode = `OP_BEQ; zero = 0; // not taken beq
      #10 opcode = `OP_BEQ; zero = 1; // taken beq
      #10 opcode = `OP_J; // j
      #10 opcode = `OP_OTHER0; funct = `OP0_JR; // jr
      #10 opcode = `OP_LUI; // lui
      #10 opcode = `OP_OTHER0; funct = `OP0_SLT; // slt
      #10 opcode = `OP_LW; // lw
      #10 opcode = `OP_LBU; // lbu
      #10 opcode = `OP_SW; // sw
      #10 opcode = `OP_SB; // sb
      #10 opcode = `OP_OTHER0; funct = `OP0_ADDM; // addm
      #10 $finish;
   end

    wire [2:0] alu_op;
    wire       writeenable, rd_src, alu_src2, except;
    wire [1:0] control_type;
    wire       mem_read, word_we, byte_we, byte_load, lui, slt, addm;

    mips_decode decode(alu_op, writeenable, rd_src, alu_src2, except, control_type,
                    mem_read, word_we, byte_we, byte_load, slt, lui, addm,
                    opcode, funct, zero);


   initial begin
      $monitor("opcode = %h funct = %h zero = %b alu_op = %b rd_src = %b alu_src2 = %b control_type = %b mem_read = %b byte_load = %b word_we = %b byte_we = %b slt = %b lui = %b writeenable = %b except = %b",
               opcode, funct, zero, alu_op, rd_src, alu_src2, control_type, mem_read, byte_load, word_we, byte_we, slt, lui, writeenable, except);
   end
endmodule // decoder_test
