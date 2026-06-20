module reg_writer_test;
reg       clock = 0;
always #1 clock = !clock;

    reg go = 0;
    reg reset = 1;
    reg direction = 0;
    reg [31:0] data;
    wire done;
    wire [4:0] regnum;

    reg_writer writer(regnum, done, go, direction, clock, reset);
    regfile rf (, , , ,regnum, data, ~done, clock, reset);

    initial begin
    #1 reset = 0;
    #1 go = 1;
    #1 go = 0; direction = 0;// Expect regnum to be 8
    #1 // Expect regnum to be 7, done to be 0
    #1 // Expect regnum to be 6, done to be 0
    #1 // Expect regnum to be 5, done to be 0
    #1 // Expect regnum to be 4, done to be 0
    #1 // Expect regnum to be 0, done to be 1
    #1
    #1
    #1
    #1
    #1
    #1 go = 1;
    #1 go = 0; direction = 1; // expect regnum to be 8
    #1 // expect regnum to be 9
    #1 // expect regnum to be 10
    #1 // expect regnum to be 11
    #1 // expect regnum to be 12
    #1 // expect regnum to be 0, done to be 1
    #1
    #1
    #1
    #1
    #1
    $finish;
    end

    initial begin
        $display("time,done,regnum");
        $monitor("%t,%d,%d # reset=%x direction=%x go=%d",
            $time, done, regnum, reset, direction, go);
    end

endmodule
