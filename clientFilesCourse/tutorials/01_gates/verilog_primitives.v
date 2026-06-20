wire   <id>, <id>, ...;
input  <id>, <id>, ...;
output <id>, <id>, ...;
 
and  <id>(out, in1, in2, ..., inN);   // N-input AND gate
or   <id>(out, in1, in2, ..., inN);   // N-input OR gate
xor  <id>(out, in1, in2, ..., inN);   // N-input XOR gate
nand <id>(out, in1, in2, ..., inN);   // N-input NAND gate (NOT AND)
nor  <id>(out, in1, in2, ..., inN);   // N-input NOR gate (NOT OR)
xnor <id>(out, in1, in2, ...., inN);  // N-input XNOR gate (NOT XOR)
not  <id>(out, in);                   // 1-input NOT gate
buf  <id>(out, in);                   // 1-input buffer: a "circuit" used to connect an input port to an output port (i.e., out = in;)