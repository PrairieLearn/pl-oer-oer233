module test;
    reg       clock = 0;
    always #1 clock = !clock;

    reg [3:0] d = 0;
    reg enable = 0;
    reg reset = 1;
    wire [3:0] q;

    register rega(q, d, clock, enable, reset);

    initial begin
      $dumpfile("test.vcd");  // name of dump file to create
      $dumpvars(0, test);     // record all signals of module "test" and sub-modules
                              // remember to change "test" to the correct
                              // module name when writing your own test benches

        #1 reset = 0;  // expect q = 0
        #1 d = 5;      // expect q = 0
        #2 enable = 1;     // expect q = 5
        #2 d = 8;      // expect q = 8
        #2 enable = 0;     // expect q = 8
        #2 d = 3;      // expect q = 8
        #2 enable = 1;     // expect q = 3
        #2 reset = 1;  // expect q = 0
        $finish;
    end

    initial begin
     $display("clock = clk enable = en reset = rst d = d q = q");
        $monitor("clk = %b en = %b rst = %b d =%d q =%d ", clock, enable, reset, d, q);
    end

endmodule