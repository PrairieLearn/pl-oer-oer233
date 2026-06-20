We provide a test bench that partially tests your code. Consider adding more test cases. You can compile your code with the provided test bench with the following command:

     iverilog -Wall -o adder adder.v adder_tb.v

which will generate an executable called 'adder' which can then be executed by the following command:

     ./adder