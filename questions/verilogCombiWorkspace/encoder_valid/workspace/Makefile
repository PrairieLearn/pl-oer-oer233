CXX = clang++
CPPFLAGS = -Wall -g

encoder_deps = encoder.v encoder_tb.v

BENCHES = encoder
.PHONY: all $(BENCHES) clean
.SECONDEXPANSION:

$(BENCHES): %: %_exe
	./$<

%_exe: $$(%_deps)
	iverilog -o $@ -Wall $^

clean:
	rm -rf *_exe *.vcd *.dSYM
