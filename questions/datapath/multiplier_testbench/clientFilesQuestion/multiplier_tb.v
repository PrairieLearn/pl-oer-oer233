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

        // Add your tests here

        #40 $finish;
    end

endmodule