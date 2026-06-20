module lru_shifter_test;
    reg       clk = 0;
    always #2 clk = !clk;

    reg[1:0] num_access = 2'b11;
    reg reset = 1;

    wire[1:0] lru;

    integer i;

    lru_shifter circuit(lru, num_access, clk, reset);

    initial begin
        $dumpfile("lru_shifter.vcd");
        $dumpvars(0, lru_shifter_test);
        #1 reset = 0;

        #4 num_access = 2'b11;
        #4 num_access = 2'b10;
        #4 num_access = 2'b00;
        #4 num_access = 2'b11;
        #4 num_access = 2'b01;
        #4 num_access = 2'b00;
        #4 num_access = 2'b10;
        #4 num_access = 2'b01;
        #4 num_access = 2'b10;
        #4 num_access = 2'b11;

        #4 $finish;
    end

    initial begin
      $display("time, lru, num_access, reset");
      $monitor("time=%d, lru=%d, num_access=%d, reset=%d",
               $time, lru, num_access, reset);
    end

endmodule
