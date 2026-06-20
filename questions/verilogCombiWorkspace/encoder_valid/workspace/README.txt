Instructions for testing your circuit

We provide a test bench that exhaustively tests your code. You can compile your code with the provided test bench with the following command:

     iverilog -Wall -o encoder_exe encoder.v encoder_tb.v

which will generate an executable called 'encoder_exe' which can then be executed by the following command:

     ./encoder_exe

Alternatively, you can use the make file to do this all for you with the following command:

     make encoder