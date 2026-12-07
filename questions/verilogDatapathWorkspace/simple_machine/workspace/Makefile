.PHONY: all clean simple_machine

all:
	@echo Please use one of the make targets specified in the handout.

simple_machine: simple_machine_exe
	./$<

simple_machine_exe: simple_machine_tb.v simple_machine.v component_lib.v
	iverilog -o $@ -Wall $^

clean:
	rm -f *_exe *.vcd