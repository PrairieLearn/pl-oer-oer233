We provide a test bench that partially tests your code. Consider adding more test cases. You can compile your code with the provided test bench with the following command:

     iverilog -Wall -o sequence3 sequence3.v sequence3_tb.v

which will generate an executable called 'sequence3' which can then be executed by the following command:

     ./sequence3