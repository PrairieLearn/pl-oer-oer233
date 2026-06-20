#include <gtest/gtest.h>
#include "utils.h"
#include "cacheblock.h" 

class CacheTest{
  public:
    uint32_t size, block_size, associativity;
    uint32_t _num_block_offset_bits, _num_index_bits, _num_tag_bits;

    CacheConfig * config;

    CacheTest() {
    	config = (CacheConfig *) malloc(sizeof(CacheConfig));
    };


  	void set_config(uint32_t c_size, uint32_t b_size, uint32_t assoc) {
  		size = c_size; 
  		block_size = b_size; 
  		associativity = assoc;

		_num_block_offset_bits = log_2(block_size);
		_num_index_bits = log_2(size / block_size / associativity);
		_num_tag_bits = 32 - _num_block_offset_bits - _num_index_bits;
		

  		*config = CacheConfig(size, block_size, associativity);
  	}

  	uint32_t get_tag(uint32_t address) const {
  		return address >> (_num_block_offset_bits + _num_index_bits );
  	}

  	uint32_t get_index(uint32_t address) const {
  		uint32_t index_mask = (1 << _num_index_bits) - 1;
		return (address >> _num_block_offset_bits) & index_mask;
  		
  	}

  	uint32_t get_block_offset(uint32_t address) const {
  		uint32_t block_offset_mask = (1 << _num_block_offset_bits) - 1;
		return address & block_offset_mask;
  		
  	}

  	uint32_t get_correct_address(uint32_t idx, uint32_t t) const {
  		uint32_t correct_address = 0;
  		correct_address |= t;
		correct_address <<= _num_index_bits;
		correct_address |= idx;
		correct_address <<= _num_block_offset_bits;
		return correct_address;
  	}

   };

class UnitTests : public testing::Test {
protected:

	virtual void SetUp() {
		c1.set_config(1, 1, 1);
		c2.set_config(4096, 64, 2);
		c3.set_config(1048576, 128, 4);
	}

	virtual void TearDown() {
		free(c1.config);
		free(c2.config);
		free(c3.config);
	}

	void ExtractTester(const CacheTest c, uint32_t address) {
		EXPECT_EQ(c.get_block_offset(address), extract_block_offset(address, *(c.config)));
		EXPECT_EQ(c.get_index(address), extract_index(address, *(c.config)));
		EXPECT_EQ(c.get_tag(address), extract_tag(address, *(c.config)));
	}

	void AddressTester(const CacheTest c, uint32_t idx, uint32_t t) {
		Cache::Block block(idx, *(c.config));
		block.set_tag(t);
		EXPECT_EQ(c.get_correct_address(idx, t), block.get_address());
	}

	void NumBitsTester(const CacheTest c) {
		EXPECT_EQ(c._num_block_offset_bits, c.config->get_num_block_offset_bits());
		EXPECT_EQ(c._num_index_bits, c.config->get_num_index_bits());
		EXPECT_EQ(c._num_tag_bits, c.config->get_num_tag_bits());
	}

	CacheTest c1;
	CacheTest c2;
	CacheTest c3;

};

TEST_F(UnitTests, Extract) {
	ExtractTester(c1, 0xcafebabe);
	ExtractTester(c2, 0x1442ab32);
	ExtractTester(c3, 0x12345678);
}

TEST_F(UnitTests, NumBits) {
	NumBitsTester(c1);
	NumBitsTester(c2);
	NumBitsTester(c3);
}

TEST_F(UnitTests, Address) {
	AddressTester(c1, 0x0, 0x12345678);
	AddressTester(c2, 0x1e, 0x155555);
	AddressTester(c3, 0x5e5, 0x33d4);
}

