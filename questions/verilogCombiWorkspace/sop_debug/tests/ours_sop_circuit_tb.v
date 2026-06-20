module test;

   // these are inputs to "circuit under test"
   reg  a, b, c, d;

   // wires for the outputs of "circuit under test"
   wire out;
  
   // the circuit under test
   sop_circuit sop1(out, a, b, c, d);  
    
   initial begin               // initial = run at beginning of simulation
                               // begin/end = associate block with initial
      
      // test all input combinations
      a = 0; b = 0; c = 0; d = 0; #10;
      a = 0; b = 0; c = 0; d = 1; #10;
      a = 0; b = 0; c = 1; d = 0; #10;
      a = 0; b = 0; c = 1; d = 1; #10;
      a = 0; b = 1; c = 0; d = 0; #10;
      a = 0; b = 1; c = 0; d = 1; #10;
      a = 0; b = 1; c = 1; d = 0; #10;
      a = 0; b = 1; c = 1; d = 1; #10;
      a = 1; b = 0; c = 0; d = 0; #10;
      a = 1; b = 0; c = 0; d = 1; #10;
      a = 1; b = 0; c = 1; d = 0; #10;
      a = 1; b = 0; c = 1; d = 1; #10;
      a = 1; b = 1; c = 0; d = 0; #10;
      a = 1; b = 1; c = 0; d = 1; #10;
      a = 1; b = 1; c = 1; d = 0; #10;
      a = 1; b = 1; c = 1; d = 1; #10;
      
      $finish;        // end the simulation
   end                      
   
   initial begin
     $monitor("abcd = %b%b%b%b  outputs = %b",
              a, b, c, d, out);
   end
endmodule // test
