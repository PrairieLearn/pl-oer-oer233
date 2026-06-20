GTEST_DIR := gtest-1.8.0
GTEST_LIB := $(GTEST_DIR)/make/gtest_main.a

CXX = clang++
CPPFLAGS = -isystem $(GTEST_DIR)/include
CXXFLAGS = -g -Wall -Werror -Wno-unused-parameter -Wno-unused-private-field -std=c++11
LD = $(CXX)
LDFLAGS =

.PHONY: all clean

all: simplecache cachesim unit_tests

cachesim: cache.o cacheblock.o cacheconfig.o cachesimulator.o main.o utils.o
	$(LD) $(LDFLAGS) -o $@ $(filter %.o,$^)

unit_tests: cacheblock.o cacheconfig.o utils.o $(GTEST_LIB) unit_tests.o
	$(LD) $(LDFLAGS) -pthread -o $@ $^


cacheblock.o: cache.h cacheblock.h counter.h memory.h cacheblock.cpp
cacheconfig.o: cacheconfig.h utils.h cacheconfig.cpp
utils.o: cacheconfig.h utils.h utils.cpp
unit_tests.o: unit_tests.cpp
cache.o: cache.h cacheblock.h cacheconfig.h cache.cpp
cachesimulator.o: cache.h cacheblock.h cacheconfig.h cachepolicy.h \
                  cachesimulator.h counter.h memory.h utils.h cachesimulator.cpp
main.o: cache.h cacheconfig.h cachepolicy.h cachesimulator.h counter.h utils.h \
        memory.h main.cpp

clean:
	rm -rf *.o *.exe simplecache cachesim unit_tests *.dSYM

$(GTEST_LIB):
	$(MAKE) -C $(dir $(GTEST_LIB)) CXX=$(CXX) gtest_main.a
