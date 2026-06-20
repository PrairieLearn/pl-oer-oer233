module example(w, x, y, z);   // new circuit definition
   output  w;                 // output of new circuit
   input   x, y, z;           // input of new circuit
   wire    a1_out, not_x;     // connecting wires
   
   not     n1(not_x, x);
   and     a1(a1_out, not_x, y); // circuit name(out, in1, in2);
   or      o1(w, a1_out, z);     // each circuit instance needs a unique name
endmodule // example done