module example(w, x, y, z);           // new circuit definition
   output  w;                         // output of new circuit
   input   x, y, z;                   // input of new circuit
   wire    a1_out, a2_out, not_x;     // connecting wires
   
   not     nx(not_x, x);              // each circuit instance needs a unique name       
   and     a1(a1_out, not_x, y, z);
   and     a2(a2_out, x, z);          // gate output first, inputs after
   or      o1(w, a1_out, a2_out);     
endmodule // example done