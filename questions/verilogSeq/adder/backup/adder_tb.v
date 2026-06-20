module adder_test;

    reg       clock = 0;
    always #1 clock = !clock;

    reg a = 0, b = 0;
    reg reset = 1;
    wire s;

    adder a1(s, a, b, clock, reset);

    initial begin
      $dumpfile("adder.vcd");  // name of dump file to create
      $dumpvars(0, adder_test);     // record all signals of module "test" and sub-modules
                              // remember to change "test" to the correct
                              // module name when writing your own test benches

        #2 reset = 0; // expect out = x
        #2 a = 1; b = 1;     // go to C1S0 and then go to C1S1
        #4 a = 0; b = 1;     // go to C1S0 and then stay there
        #4 a = 1; b = 1;     // go to C1S1 and then stay there
        #4 a = 1; b = 0;     // go to C1S0 and then stay there
        #4 a = 1; b = 1;     // go to C1S1
        #2 a = 0; b = 0;     // go to C0S1
        #2 a = 1; b = 1;     // go to C1S0
        #2 a = 0; b = 0;     // go to C0S1
        #2 a = 0; b = 0;     // go to C0S0 and then stay there
        #4 a = 0; b = 1;     // go to C0S1 and then stay there
        #4 a = 0; b = 0;     // go to C0S0
        #2 a = 1; b = 0;     // go to C0S1 and then stay there
        #4 reset = 1;
        #2                   
        $finish;
    end

    initial begin
     $display("clock = csk inputs = a, b  outputs = s");
        $monitor("clk = %b a = %b b = %b o = %b ", clock, a, b, s);
    end

endmodule