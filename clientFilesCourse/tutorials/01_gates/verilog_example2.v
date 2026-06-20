module example2(w, x, y, z);               // new circuit definition
   output  w;                              // output of new circuit
   input   x, y, z;                        // input of new circuit
   wire    o1_out, o2_out, not_x, not_y;   // connecting wires
   
   not     nx(not_x, x);
   not     ny(not_y, y);
   or      o1(o1_out, not_x, y, z);  // each circuit instance needs a unique name
   or      o2(o2_out, not_y, z);     // primitive gates can have 2 or more inputs
   and     a1(w, o1_out, o2_out, x); 
endmodule // example done