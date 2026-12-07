.PHONY: all clean multiplier
all:
	@echo Please use one of the make targets specified in the handout.


multiplier: multiplier_exe
	./$<

multiplier_exe: multiplier_tb.v multiplier.v component_lib.v
	iverilog -o $@ -Wall $^

clean:
	rm -f *_exe *.vcd
