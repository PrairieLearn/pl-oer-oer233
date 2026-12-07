module multiplier_test;
    reg       clk = 0;
    always #2 clk = !clk;

    reg[3:0] X = 4'd9;
    reg[3:0] Y = 4'd5;
    reg start = 0;
    reg reset = 1;

    wire[7:0] product;
    wire done;

    integer i;

    multiplier circuit(product, done, X, Y, start, clk, reset);

    initial begin
        $dumpfile("multiplier.vcd");
        $dumpvars(0, multiplier_test);
        #1 reset = 0;

        // Test 1
        $display("\n\nTest 1: multiply 9 by 5");

        #4 start = 1;
        #4 start = 0;

        #36 $finish;
    end

    initial begin
      $display("time, product, done, X, Y, start, reset");
      $monitor("time=%d, product=%d, done=%d, X=%d, Y=%d, start=%d, reset=%d",
               $time, product, done, X, Y, start, reset);
    end

endmodule
