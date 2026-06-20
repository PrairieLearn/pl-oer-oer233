module adder(s, a, b, clock, reset);

  input a, b;     // data input
  input clock, reset; // synchronizing inputs

  output s;     // sum output

  // Declare one wire per current state variable
  // We like to put s in front of state variables
  wire sC0S0, sC0S1, sC1S0, sC1S1;

  // Declare one wire per next-state variable
  // Assign a next-state Boolean expression, where
  // the Boolean expression reflects all state transitions
  // entering a state bubble.
  // Use reset to indicate start state. Start state
  // should be OR'd with reset. All other states
  // should be AND'd with ~reset.

  wire sC0S0_next = (sC0S0 & ~a & ~b | sC0S1 & ~a & ~b) | reset;
  wire sC0S1_next = (sC0S0 & ~a & b | sC0S0 & a & ~b | sC0S1 & ~a & b | sC0S1 & a & ~b | sC1S0 & ~a & ~b | sC1S1 & ~a & ~b) & ~reset;
  wire sC1S0_next = (sC0S0 & a & b | sC0S1 & a & b | sC1S0 & ~a & b | sC1S0 & a & ~b | sC1S1 & a & ~b | sC1S1 & ~a & b) & ~reset;
  wire sC1S1_next = (sC1S0 & a & b | sC1S1 & a & b) & ~reset;

  // Instantiate one D flip-flop per state
  dffe fsC0S0(sC0S0, sC0S0_next, clock, 1'b1, 1'b0);
  dffe fsC0S1(sC0S1, sC0S1_next, clock, 1'b1, 1'b0);
  dffe fsC1S0(sC1S0, sC1S0_next, clock, 1'b1, 1'b0);
  dffe fsC1S1(sC1S1, sC1S1_next, clock, 1'b1, 1'b0);

  // Assign output to be 1 by OR'ing all states that output 1
  assign s = sC0S1 | sC1S1;
endmodule // end adder


// Don't mess with the stuff below! It is a perfectly functional D flip flop with 
// enable module that we will always provide if you need it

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