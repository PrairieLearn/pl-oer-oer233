module test;

   // these are inputs to "circuit under test"
   reg a = 0;
   reg b = 0;
   always #4 b = !b;
   reg c = 0;
   always #2 c = !c;
   reg d = 0;
   always #1 d = !d;  
   // wires for the outputs of "circuit under test"
   wire out;
  
   // the circuit under test
   circuit tt_c(out, a, b, c, d);  
    
   initial begin               // initial = run at beginning of simulation
                               // begin/end = associate block with initial
   $dumpfile("test.vcd");  // name of dump file to create
   $dumpvars(0, test);     // record all signals of module "test"       
      // test all input combinations
     #8 a = 1;
     #7;
     $finish;        // end the simulation
   end                      
   
   initial begin
       $monitor("abcd = %b%b%b%b out = %b", a, b, c, d, out);
   end
endmodule // test