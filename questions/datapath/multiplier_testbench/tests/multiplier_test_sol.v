module multiplier_test;

    reg clk = 0;
    always #2 clk = !clk;

    reg [3:0] X = 4'd9;
    reg [3:0] Y = 4'd5;
    reg start = 0;
    reg reset = 1;

    wire [7:0] product;
    wire done;

    multiplier circuit(product, done, X, Y, start, clk, reset);

    initial begin
        #1 reset = 0;

        X = 4'd9; Y = 4'd5;
        #4 start = 1;
        #4 start = 0;
        #40;

        // zero mul
        X = 4'd0; Y = 4'd7;
        #4 start = 1;
        #4 start = 0;
        #40;

        // mul by 1
        X = 4'd1; Y = 4'd6;
        #4 start = 1;
        #4 start = 0;
        #40;

        // Delay start for at least 3 cycles
        X = 4'd3; Y = 4'd7;
        start = 0;
        #20;
        start = 1;
        #4 start = 0;
        #40;

        // Multiple multiplications
        X = 4'd4; Y = 4'd6;
        #4 start = 1;
        #4 start = 0;
        #40;

        X = 4'd7; Y = 4'd3;
        #4 start = 1;
        #4 start = 0;
        #40;

        // Assert start again during multiplication
        X = 4'd8; Y = 4'd7;
        #4 start = 1;
        #4 start = 0;
        #8 start = 1;
        #4 start = 0;
        #40;

        // Start high for at least 2 cycles
        X = 4'd6; Y = 4'd5;
        #4 start = 1;
        #8 start = 0;
        #40;

        // Never assert start for at least 8 cycles
        X = 4'd2; Y = 4'd9;
        start = 0;
        #32;

        $finish;
    end

endmodule