.PHONY: all clean lru_shifter
all:
	@echo Please use one of the make targets specified in the handout.


lru_shifter: lru_shifter_exe
	./$<

lru_shifter_exe: lru_shifter_tb.v lru_shifter.v component_lib.v
	iverilog -o $@ -Wall $^

clean:
	rm -f *_exe *.vcd
