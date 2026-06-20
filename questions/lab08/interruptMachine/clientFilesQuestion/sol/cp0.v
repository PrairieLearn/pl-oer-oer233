`define STATUS_REGISTER 5'd12
`define CAUSE_REGISTER  5'd13
`define EPC_REGISTER    5'd14

module cp0(rd_data, EPC, TakenInterrupt,
           wr_data, regnum, next_pc,
           MTC0, ERET, TimerInterrupt, clock, reset);
    output [31:0] rd_data;
    output [29:0] EPC;
    output        TakenInterrupt;
    input  [31:0] wr_data;
    input   [4:0] regnum;
    input  [29:0] next_pc;
    input         MTC0, ERET, TimerInterrupt, clock, reset;

    wire [31:0] w_enables;
    decoder32 decoder(w_enables, regnum, MTC0);

    wire [31:0] user_status;
    register #(32) user_status_reg(user_status, wr_data, clock, w_enables[12], reset);

    wire exception_level;
    dffe exception_level_reg(exception_level, 1'b1, clock, TakenInterrupt, reset | ERET);

    wire [29:0] EPC_mux_out;
    mux2v #(30) EPC_mux(EPC_mux_out, wr_data[31:2], next_pc, TakenInterrupt);
    register #(30) EPC_reg(EPC, EPC_mux_out, clock, w_enables[14] | TakenInterrupt, reset);

    wire [31:0] status_register = { 16'b0, user_status[15:8], 6'b0, exception_level, user_status[0] };
    wire [31:0] cause_register = { 16'b0, TimerInterrupt, 15'b0 };
    wire [31:0] epc_register = { EPC, 2'b0 };
    mux32v #(32) rd_data_mux(rd_data, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, status_register, cause_register, epc_register,
                             0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, regnum);

    assign TakenInterrupt = cause_register[15] & status_register[15] & ~status_register[1] & status_register[0];
endmodule
