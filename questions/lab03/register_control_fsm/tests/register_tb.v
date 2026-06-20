module reg_test;
    reg       clk = 0, enable = 0, reset = 1;  // start by reseting the register file

    /* Make a regular pulsing clock with a 10 time unit period. */
    always #5 clk = !clk;

    reg [31:0] d;
    wire [31:0] q;

    initial begin
        # 5  reset = 0; enable = 0;     // Reset the register 
        # 10  enable = 1; d = 32'hDEADC0DE;
        # 20  reset = 1;
        # 10  reset = 0;
        # 10  enable = 1; d = 32'hDEADC0DE;
        # 10  enable = 0;
        # 10  d = 32'hDEADBEEF;
        # 700 $finish;
    end

    register reg1(q, d, clk, enable, reset);
    
    initial begin
       $display("time,q");
       $monitor("%t,%d # reset=%x enable=%x d=%x",
                $time, q, reset, enable, d);
    end
   
endmodule // test
