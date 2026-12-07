module sequence3(o, i, clock, reset);

  input i;             // data input
  input clock, reset;  // synchronizing inputs

  output o;

  // Declared wires match the necessary wires in the circuit diagram

  wire sStart, sA, sB, sC; 

  // Declare one wire per next-state variable
  // Each next-state wire should be assigned a Boolean expression that matches
  // the circuit diagram.
  // The reset signal is synchronously resetting the FSM to the sStart state

  wire sStart_next; // FINISH THIS LINE
  // IMPLEMENT THE BOOLEAN EXPRESSION FOR EACH NEXT STATE EXPRESSION 
  // AS SHOWN IN THE CIRCUIT DIAGRAM

  dffe fsStart(sStart, sStart_next, clock, 1'b1, 1'b0);

  // FINISH THE REST OF THE FLIP-FLOP MODULES

  // Set the output to be equal to the OR of all states that output 1
  assign o;// FINISH THIS LINE
  // DERIVE A BOOLEAN EXPRESSION FOR THE OUTPUT BASED ON THE STATE
endmodule // end odd_counter

// DO NOT TOUCH ANYTHING BELOW HERE
// dffe: D-type flip-flop with enable
//
// q      (output) - Current value of flip flop
// d      (input)  - Next value of flip flop
// clk    (input)  - Clock (positive edge-sensitive)
// enable (input)  - Load new value? (yes = 1, no = 0)
// reset  (input)  - Asynchronous reset   (reset =  1)
//
module dffe(q, d, clk, enable, reset);
   output q;
   reg    q;
   input  d;
   input  clk, enable, reset;

   always@(reset)
     if (reset == 1'b1)
       q <= 0;

   always@(posedge clk)
     if ((reset == 1'b0) && (enable == 1'b1))
       q <= d;
endmodule // dffe