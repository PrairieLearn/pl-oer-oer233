We provide a test bench that partially tests your code. Consider adding more test cases. You can compile your code with the provided test bench with the following command:

     iverilog -Wall -o reg reg.v reg_tb.v

which will generate an executable called 'reg' which can then be executed by the following command:

     ./reg