module test;

   // these are inputs to "circuit under test"
   reg A=0;
   reg B=0;
   reg Cin=0;
  
   // wires for the outputs of "circuit under test"
   wire out;
  
   // the circuit under test
   sc2_block sc2(S, Cout, A, B, Cin);  
    
   initial begin               // initial = run at beginning of simulation
                               // begin/end = associate block with initial
      
      // test all input combinations
      A = 0; B = 0; Cin = 0; #10
      A = 0; B = 0; Cin = 1; #10
      A = 0; B = 1; Cin = 0; #10
      A = 0; B = 1; Cin = 1; #10
      A = 1; B = 0; Cin = 0; #10
      A = 1; B = 0; Cin = 1; #10
      A = 1; B = 1; Cin = 0; #10
      A = 1; B = 1; Cin = 1; #10
          
      $finish;        // end the simulation
   end                      
   
   initial begin
     $monitor("inputs = %b %b %b  outputs = %b %b   ",
              A, B, Cin, S, Cout);
   end
endmodule // test
