module sequence_test;

    reg       clock = 0;
    always #1 clock = !clock;

    reg i = 0;
    reg reset = 1;
    wire out;

    sequence3 basic(out, i, clock, reset);

    initial begin
      $dumpfile("sequence3.vcd");  // name of dump file to create
      $dumpvars(0, sequence_test);     // record all signals of module "test" and sub-modules
                              // remember to change "test" to the correct
                              // module name when writing your own test benches

        #1 reset = 0; // expect out = x
        #1 i = 0;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 0;     // expect out = 1
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 0;     // expect out = 1
        #2 i = 0;     // expect out = 0
        $finish;
    end

    initial begin
     $display("clock = csk inputs = i  outputs = o");
        $monitor("clk = %b i = %b  o = %b ", clock, i, out);
    end

endmodule