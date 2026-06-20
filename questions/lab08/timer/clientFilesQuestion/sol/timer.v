module timer(TimerInterrupt, cycle, TimerAddress,
             data, address, MemRead, MemWrite, clock, reset);
    output        TimerInterrupt;
    output [31:0] cycle;
    output        TimerAddress;
    input  [31:0] data, address;
    input         MemRead, MemWrite, clock, reset;

    wire 		  io_address = address == 'hffff001c;
    wire 		  TimerRead = io_address & MemRead;
    wire 		  TimerWrite = io_address & MemWrite;

    wire [31:0] cycle_out, cycle_plus1;
    register cycle_counter(cycle_out, cycle_plus1, clock, 1'b1, reset);
    alu32 cycle_adder(cycle_plus1, , , `ALU_ADD, cycle_out, 1);
    tristate t(cycle, cycle_out, TimerRead);

    wire [31:0] interrupt_cycle;
    register #(, 'hffffffff) interrupt_cycle_reg(interrupt_cycle, data, clock, TimerWrite, reset);

    wire acknowledge_address = address == 'hffff006c;
    wire Acknowledge = acknowledge_address & MemWrite;
    assign TimerAddress = io_address | acknowledge_address;

    dffe interrupt_line(TimerInterrupt, 1'b1, clock, cycle_out == interrupt_cycle, Acknowledge | reset);
endmodule
