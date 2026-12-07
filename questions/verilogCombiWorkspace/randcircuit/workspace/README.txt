INSTRUCTIONS FOR TESTING YOUR CIRCUIT

We provide a test bench (modular_tb.v) that exhaustively tests 
your code, you do not need to modify it unless you want to explore. 
You will need to modify modular.v. You can compile your code with 
the provided test bench with the following command:

iverilog -Wall -o modular modular.v modular_tb.v

which will generate an executable called modular which can then 
be executed by the following command:

./modular

Running the executable will create a printout to the terminal that 
essentially draws a truth table of what your circuit actually 
implemented