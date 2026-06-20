CFLAGS = -Wall -g -O2
CXX = clang
LIBS = -lm

all: transpose

main-transpose.o: main-transpose.cpp transpose.h
	$(CXX) $(CFLAGS) -c main-transpose.cpp

transpose.o: transpose.cpp transpose.h
	$(CXX) $(CFLAGS) -c transpose.cpp

transpose: main-transpose.o transpose.o
	$(CXX) $(CFLAGS) main-transpose.o transpose.o -o transpose

clean:
	rm -f *.o *.exe transpose
