module encoder_test;

   reg I3 = 0;
   reg I2 = 0;
   always #4 I2 = !I2;
   reg I1 = 0;
   always #2 I1 = !I1;
   reg I0 = 0;
   always #1 I0 = !I0;
   
   initial begin
      
     #8 I3 = 1;
     #7;
     $finish;
   end

   wire O1, O0, valid;
   encoder c1(O1, O0, valid, I3, I2, I1, I0);    

   initial
       $monitor("I3I2I1I0 = %b%b%b%b O1O0 = %b%b valid = %b", I3, I2, I1, I0, O1, O0, valid);
 
   
endmodule // encoder_test