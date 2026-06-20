Instructions for testing your circuit

We provide a test bench that exhaustively tests your code. You can compile your code with the provided test bench with the following command:

     iverilog -Wall -o tt tt.v tt_tb.v

which will generate an executable called 'tt' which can then be executed by the following command:

     ./tt