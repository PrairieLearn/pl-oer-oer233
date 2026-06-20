module ex_test;            // example_test is the name of a wrapper module that we are using to test the module example
 
    // This section declares a set of signals and wires inside module ex_test
    // that we will to test one instance of our circuit example

    reg a, b;                   // these are inputs to "circuit under test"
                                // use "reg" not "wire" so you can assign a value
                                // "reg" stands for register, registers store state unlike wires
                                // we'll teach you about registers later in the semester
    wire x, y;                  // wires for the outputs of "circuit under test"
 
    example ex1 (x, y, a, b);  // the circuit under test

    // This section describes the simulation we want to run on example  

    initial begin               // initial = run at beginning of simulation
                                // begin/end = associate block with initial
  
        $dumpfile("ex.vcd");    // name of dump file to create (used for waveform viewer)
        $dumpvars(0,ex_test);   // record all signals of module "ex_test" and sub-modules
                                // remember to change "ex_test" to the correct
                                // module name when writing your own test benches
                                // record will be printed to the terminal
         
        // test all four input combinations
        // remember that 2 inputs means 2^2 = 4 combinations
        // 3 inputs would mean 2^3 = 8 combinations to test, and so on
        // this is very similar to the input columns of a truth table
        a = 0; b = 0; # 10;     // set initial values and wait 10 time units
        a = 0; b = 1; # 10;     // change inputs and then wait 10 time units
        a = 1; b = 0; # 10;     // as above
        a = 1; b = 1; # 10;
  
        $finish;                // end the simulation
    end                      
  
    // This section describes which signals from the simulation we want to print to the terminal
    // and how we want to format it

    initial
        $monitor("At time %2t, a = %d b = %d x = %d y = %d",
                 $time, a, b, x, y); // Anytime one of the parameter values changes, the
                                     // string will be printed to terminal. Uses C-like
                                     // `printf` syntax. (`%d` to format as a decimal integer).
                                     // Can use `%b` for binary formatting.
endmodule // ex_test