module sequence_test;
reg       clock = 0;
always #1 clock = !clock;

    reg i = 0;
    reg reset = 1;
    wire out;

    sequence3 basic(out, i, clock, reset);

    initial begin
        #1 reset = 0; // expect out = x
        #1 i = 0;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 1
        #2 i = 0;     // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 1;     // expect out = 0
        #2 i = 0;     // expect out = 0
        #2 i = 0;     // expect out = 1
        #2 i = 0;     // expect out = 0
        $finish;
    end

    initial begin
        $monitor("clk = %b i = %b  o = %b ", clock,i, out);
    end

endmodule