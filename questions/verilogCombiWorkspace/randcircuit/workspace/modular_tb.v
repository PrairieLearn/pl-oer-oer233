module test;

   // these are inputs to "circuit under test"
   reg A=0;
   reg B=0;
   reg C=0;
  
   // wires for the outputs of "circuit under test"
   wire X, Y;
  
   // the circuit under test
   modular m1(X, Y, A, B, C);  
    
   initial begin               // initial = run at beginning of simulation
                               // begin/end = associate block with initial
      
      $dumpfile("modular.vcd");  // name of dump file to create
      $dumpvars(0, test);     // record all signals of module "test" and sub-modules
                              // remember to change "test" to the correct
                              // module name when writing your own test benches

      // test all input combinations
      A = 0; B = 0; C = 0; #10
      A = 0; B = 0; C = 1; #10
      A = 0; B = 1; C = 0; #10
      A = 0; B = 1; C = 1; #10
      A = 1; B = 0; C = 0; #10
      A = 1; B = 0; C = 1; #10
      A = 1; B = 1; C = 0; #10
      A = 1; B = 1; C = 1; #10
          
      $finish;        // end the simulation
   end                      
   
   initial begin
     $display("inputs = A B C  outputs = X Y");
     $monitor("inputs = %b %b %b  outputs = %b %b  ",
              A, B, C, X, Y);
   end
endmodule // test

module modD(U, W, G, H);
    output U, W;
    input  G, H;

    assign U = ~G;
    assign W = G | H;

endmodule // modD

module modE(V, M, N, O);
    output V;
    input  M, N, O;

    assign V = ~M & ~N & ~O | ~M & N | M & ~N & O | M & N & O;

endmodule // modE

module modF(S, T, J, K, L);
    output S, T;
    input  J, K, L;

    assign S = ~J & ~K & ~L | ~J & K & L | J & ~L;
    assign T = ~J & K | J & ~K | J & L;

endmodule // modF