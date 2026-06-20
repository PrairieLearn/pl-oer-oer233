module encoder_test;

   reg I3 = 0;
   reg I2 = 0;
   reg I1 = 0;
   reg I0 = 0;
   
   initial begin
     $dumpfile("encoder_test.vcd");
     $dumpvars(0, encoder_test);
      
     #1 I0 = 1;
     $finish;
   end

   wire O1, O0, valid;
   encoder c1(O1, O0, valid, I3, I2, I1, I0);    

   initial
       $monitor("I3I2I1I0 = %b%b%b%b O1O0 = %b%b valid = %b", I3, I2, I1, I0, O1, O0, valid); 
   
endmodule // encoder_test