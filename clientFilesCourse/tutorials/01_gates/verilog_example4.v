module example(f, g, x, y, z);        // new circuit definition
   output  f, g;                      // outputs of new circuit
   input   x, y, z;                   // inputs of new circuit
   wire    a1_out, a2_out, a3_out, a4_out, not_x, not_y;     
   
   // complemented variables
   not     nx(not_x, x);              
   not     ny(not_y, y);    

   // f output
   and     a1(a1_out, not_x, y, z);
   and     a2(a2_out, x, z);         
   or      o1(f, a1_out, a2_out);     

   // g output
   and     a3(a3_out, not_x, y);
   and     a4(a4_out, x, not_y);
   or      o2(g, a3_out, a4_out, z);

endmodule // example done