// dffe: D-type flip-flop with enable and parameter-based reset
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

   parameter reset_val = 0;

   always@(reset)
     if (reset == 1'b1)
       q <= reset_val;

   always@(posedge clk)
     if ((reset == 1'b0) && (enable == 1'b1))
       q <= d;
endmodule // dffe

// register: Register with enable and parameter-based width
//
// q      (output) - Current value of register
// d      (input)  - Next value of register
// clk    (input)  - Clock (positive edge-sensitive)
// enable (input)  - Load new value? (yes = 1, no = 0)
// reset  (input)  - Asynchronous reset   (reset =  1)
//
module register(q, d, clk, enable, reset);
   parameter width = 4;

   output [(width-1):0] q;
   reg    [(width-1):0] q;
   input  [(width-1):0] d;
   input  clk, enable, reset;

   always@(reset)
     if (reset == 1'b1)
       q <= 0;

   always@(posedge clk)
     if ((reset == 1'b0) && (enable == 1'b1))
       q <= d;
endmodule // register

/// Multiplexer: Selects between values A and B
//  out: A when select is 0, B when select is 1
module mux2(out, A, B, select);
  parameter
     width = 4;

  output    [(width-1):0] out;
  input     [(width-1):0] A, B;
  input     select;
  assign out = (A & {width{~select}}) | (B & {width{select}});
endmodule // mux2

/// Left shifter: Shifts a value to the left by one bit
module left_shifter(out, in);
  parameter
     width = 4;

  output    [(width-1):0] out;
  input     [(width-1):0] in;
  assign out = in << 1;
endmodule // left_shifter

/// Right shifter: Shifts a value to the right by one bit
module right_shifter(out, in);
  parameter
     width = 4;

  output    [(width-1):0] out;
  input     [(width-1):0] in;
  assign out = in >> 1;
endmodule // right_shifter

/// ALU: Outputs 0 or the sum of A and B
//  out: 0 when OP is 0, A + B when OP is 1
module alu(out, A, B, OP);
  parameter
     width = 4;

  output    [(width-1):0] out;
  input     [(width-1):0] A, B;
  input     OP;
  assign out = (A + B) & {width{OP}};
endmodule // alu

/// Zero detector: Checks whether a 4-bit value is zero
//  zero: 1 if in is equal to zero
module isZero(zero, in);
  output    zero;
  input     [3:0] in;
  assign zero = ~(in[3] | in[2] | in[1] | in[0]);
endmodule // isZero

// multiplier_control: Parallel multiplier control FSM
//
// LAB    (output) - Load registers A and B? (yes = 1, no = 0)
// LP     (output) - Load register P? (yes = 1, no = 0)
// SAB    (output) - Select shifted A and B? (yes = 1, no = 0)
// OP     (output) - Add A and P? (yes = 1, no = 0)
// done   (output) - Multiplication complete? (yes = 1, no = 0)
// start  (input)  - Start a multiplication? (yes = 1, no = 0)
// B_zero (input)  - Is register B equal to 0? (yes = 1, no = 0)
// B_lsb  (input)  - Least-significant bit of register B
// clk    (input)  - Clock (positive edge-sensitive)
// reset  (input)  - Synchronous reset for states (reset =  1)
//
module multiplier_control(LAB, LP, SAB, OP, done, start, B_zero, B_lsb, clk, reset);
   output LAB, LP, SAB, OP, done;
   input  start, B_zero, B_lsb;
   input  clk, reset;

   wire wait_state, while_state, shift_state, add_state, done_state;
   wire wait_next, while_next, shift_next, add_next, done_next;

   assign wait_next = ((wait_state & ~start) | done_state) | reset;
   assign while_next = ((wait_state & start) | shift_state | add_state) & ~reset;
   assign shift_next = (while_state & ~B_zero & ~B_lsb) & ~reset;
   assign add_next = (while_state & ~B_zero & B_lsb) & ~reset;
   assign done_next = (while_state & B_zero) & ~reset;

   dffe #(1) wait_bit(wait_state, wait_next, clk, 1'b1, 1'b0);
   dffe while_bit(while_state, while_next, clk, 1'b1, 1'b0);
   dffe shift_bit(shift_state, shift_next, clk, 1'b1, 1'b0);
   dffe add_bit(add_state, add_next, clk, 1'b1, 1'b0);
   dffe done_bit(done_state, done_next, clk, 1'b1, 1'b0);

   assign LAB = wait_state | shift_state | add_state;
   assign LP = wait_state | add_state;
   assign SAB = shift_state | add_state;
   assign OP = add_state;
   assign done = done_state;
endmodule // multiplier_control
