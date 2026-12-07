CXX = clang++
CPPFLAGS = -Wall -g

.PHONY: all clean register
all: register_exe example_generator generator
register: register_exe
	./$<
register_exe: register.v register_tb.v
	iverilog -o $@ -Wall $^
example_generator: example_generator.cpp
	$(CXX) $(CPPFLAGS) -o $@ $<
generator: generator.cpp
	$(CXX) $(CPPFLAGS) -o $@ $<
	
clean:
	rm -rf example_generator generator register_exe *.exe *.vcd *.dSYM