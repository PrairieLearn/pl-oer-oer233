We provide a test bench that partially tests your code. Consider adding more test cases. You can compile your code with the provided test bench with the following command:

     iverilog -Wall -o odd_counter odd_counter.v odd_counter_tb.v

which will generate an executable called 'odd_counter' which can then be executed by the following command:

     ./odd_counter