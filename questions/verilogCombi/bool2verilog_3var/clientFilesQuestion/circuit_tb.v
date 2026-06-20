module test;

   // these are inputs to "circuit under test"
   reg x=0;
   reg y=0;
   reg z=0;
  
   // wires for the outputs of "circuit under test"
   wire out;
  
   // the circuit under test
   circuit cir(out, x, y, z);  
    
   initial begin               // initial = run at beginning of simulation
                               // begin/end = associate block with initial
      
      $dumpfile("test.vcd");  // name of dump file to create
      $dumpvars(0, test);     // record all signals of module "test" and sub-modules
                              // remember to change "test" to the correct
                              // module name when writing your own test benches

      // test all input combinations
      x = 0; y = 0; z = 0; #10
      x = 0; y = 0; z = 1; #10
      x = 0; y = 1; z = 0; #10
      x = 0; y = 1; z = 1; #10
      x = 1; y = 0; z = 0; #10
      x = 1; y = 0; z = 1; #10
      x = 1; y = 1; z = 0; #10
      x = 1; y = 1; z = 1; #10
          
      $finish;        // end the simulation
   end                      
   
   initial begin
     $display("inputs = x y z  outputs = out");
     $monitor("inputs = %b %b %b  outputs = %b   ",
              x, y, z, out);
   end
endmodule // test
