CXX = clang++
CXXFLAGS = -g -Wall -Werror -Wno-unused-parameter -Wno-unused-private-field -std=c++11
LD = $(CXX)
LDFLAGS =

.PHONY: all clean

all: simplecache

simplecache: simplecache_main.o simplecache.o
	$(LD) $(LDFLAGS) -o $@ $^

simplecache_main.o: simplecache.h simplecache_main.cpp
simplecache.o: simplecache.h simplecache.cpp

clean:
	rm -rf *.o *.exe simplecache
