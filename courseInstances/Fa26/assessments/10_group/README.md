## Problems to expect for GA10
1. Students don't read the instructions and miss that la also assigns to $1 . I've added an even stronger hint.
2. Students don't fully understand that sw and sb modify the data memory in question 3. Be ready to explain
3. sum_array is the only question all semester that strictly enforces a calling convention that requires all registers to be callee save. It is good practice for writing the interrupt handler though
4. It's okay for students to solve Q5 without using modulus and bit shifts. In fact, it's encouraged!
5. Students will almost guaranteed forget to save the argument registers and temp on the stack in Q7. Students are also likely to forget their `jr $ra`.  If they get an extra weird number like 268500992 in front of their output, they forgot `jr $ra`
