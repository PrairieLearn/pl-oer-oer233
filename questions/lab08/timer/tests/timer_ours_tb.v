`define TIMER_ADDRESS       32'hffff001c
`define ACKNOWLEDGE_ADDRESS 32'hffff006c

module timer_test;
   reg  [31:0] address = 0, data = 0;
   reg         MemRead = 0, MemWrite = 0;
   reg         clock = 0;
   always #5   clock = !clock;
   reg         reset = 1;

   initial begin
      // $dumpfile("timer.vcd");
      // $dumpvars(0, timer_test);

      # 10;

      // count for a while
      reset = 0;
      address = `TIMER_ADDRESS;
      MemRead = 1;
      MemWrite = 0;

      # 40;

      // request a timer interrupt
      address = `TIMER_ADDRESS;
      data = 6;
      MemRead = 0;
      MemWrite = 1;

      # 10;

      // start reading again
      address = `TIMER_ADDRESS;
      MemRead = 1;
      MemWrite = 0;

      # 40;

      // wait for interrupt to happen
      // then acknowledge it
      address = `ACKNOWLEDGE_ADDRESS;
      MemRead = 0;
      MemWrite = 1;

      # 10;

      // request a timer interrupt
      address = `TIMER_ADDRESS;
      data = 15;
      MemRead = 0;
      MemWrite = 1;

      # 10;
      address = `TIMER_ADDRESS;
      data = 13;
      MemRead = 0;
      MemWrite = 1;

      # 10;
      MemWrite = 0;
      MemRead = 1;

      # 20;

      address = `ACKNOWLEDGE_ADDRESS;
      MemRead = 0;
      MemWrite = 1;

      # 10;

      address = `TIMER_ADDRESS;
      MemWrite = 0;
      MemRead = 1;

      # 10;

      address = 32'h1444;
      MemWrite = 1;
      MemRead = 0;

      # 10;

      address = 32'h1444;
      MemWrite = 0;
      MemRead = 1;
      data = 17;

      # 10;
      // request a timer interrupt
      address = `TIMER_ADDRESS;
      data = 26;
      MemRead = 0;
      MemWrite = 1;

      # 10;
      reset = 1;
      address = `TIMER_ADDRESS;
      MemRead = 1;
      MemWrite = 0;

      # 10;
      reset = 0;

      # 100;

      $finish;
   end

   wire        TimerInterrupt, TimerAddress;
   wire [31:0] cycle;
   timer t(TimerInterrupt, cycle, TimerAddress,
           data, address, MemRead, MemWrite, clock, reset);

   initial
     $monitor("time = %0t TimerInterrupt = %b TimerAddress = %b cycle = %0d",
              $time, TimerInterrupt, TimerAddress, cycle);
endmodule
