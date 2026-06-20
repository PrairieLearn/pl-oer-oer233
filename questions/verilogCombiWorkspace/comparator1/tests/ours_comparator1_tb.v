module comparator1_test;

   reg pin = 0;
   reg qin = 0;
   always #4 qin = !qin;
   reg a = 0;
   always #2 a = !a;
   reg b = 0;
   always #1 b = !b;
   
   initial begin
      
     #8 pin = 1;
     #7;
     $finish;
   end

   wire pout, qout;
   comparator1 c1(pout, qout, a, b, pin, qin);    

   initial
       $monitor("pin,qin = %b%b ab = %b%b pout,qout = %b%b", pin, qin, a, b, pout, qout);
 
   
endmodule // comparator1_test
