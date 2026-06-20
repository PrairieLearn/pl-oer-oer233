module odd_counter_test;
reg       clock = 0;
always #1 clock = !clock;


    reg i = 0;
    reg reset = 1;
    wire out;

    odd_counter basic(out, i, clock, reset);

    initial begin
      $dumpfile("test.vcd");  // name of dump file to create
      $dumpvars(0, odd_counter_test);     // record all signals of module "test" and sub-modules
                              // remember to change "test" to the correct
                              // module name when writing your own test benches

        #1 reset = 0; // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 1
        #2 i = 1;     // expect out = 1
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 1
        #2 i = 1;     // expect out = 1
        #2 i = 0;     // expect out = 0
        $finish;
    end

    initial begin
     $display("time = t inputs = i  outputs = o");
        $monitor("t = %t, i = %b  o = %b ", $time, i, out);
    end

endmodule