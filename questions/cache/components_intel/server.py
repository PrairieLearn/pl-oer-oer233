from cachesim.utility_functions import CacheConfig, get_random_address, convert_to_hex, grade_hex_answers, parse_hex_answers

def generate(data):
    addr_bits = 36

    instruction_addr = get_random_address(addr_bits, trailing_zeros = 2, minimum_value = 2**24)
    data_addr = get_random_address(addr_bits, minimum_value = 2**24)

    data['params']['intel_instr_addr'] = instruction_addr
    data['params']['intel_data_addr'] = data_addr

    L1Instruction = CacheConfig(32*1024, 64, 4, addr_bits)
    Itag, Iindex, Ioffset = L1Instruction.parse_address(instruction_addr)

    L1Data = CacheConfig(32*1024, 64, 8, addr_bits)
    Dtag, Dindex, Doffset = L1Data.parse_address(data_addr)

    data["correct_answers"]["intel_l1_inst_tag"] = Itag
    data["correct_answers"]["intel_l1_inst_index"] = Iindex
    data["correct_answers"]["intel_l1_inst_offset"] = Ioffset
    data["correct_answers"]["intel_l1_data_tag"] = Dtag
    data["correct_answers"]["intel_l1_data_index"] = Dindex
    data["correct_answers"]["intel_l1_data_offset"] = Doffset

    L2 = CacheConfig(256*1024, 64, 8, addr_bits)
    Dtag, Dindex, Doffset = L2.parse_address(data_addr)

    data["correct_answers"]["intel_l2_tag"] = Dtag
    data["correct_answers"]["intel_l2_index"] = Dindex
    data["correct_answers"]["intel_l2_offset"] = Doffset


    addr_bits = 37
    data_addr = get_random_address(addr_bits, minimum_value = 2**24)
    data['params']['amd_data_addr'] = data_addr

    L1Data = CacheConfig(32*1024, 64, 8, addr_bits)
    Dtag, Dindex, Doffset = L1Data.parse_address(data_addr)

    data["correct_answers"]["AMD_l1_tag"] = Dtag
    data["correct_answers"]["AMD_l1_index"] = Dindex
    data["correct_answers"]["AMD_l1_offset"] = Doffset

    L2 = CacheConfig(512*1024, 64, 8, addr_bits)
    Dtag, Dindex, Doffset = L2.parse_address(data_addr)

    data["correct_answers"]["AMD_l2_tag"] = Dtag
    data["correct_answers"]["AMD_l2_index"] = Dindex
    data["correct_answers"]["AMD_l2_offset"] = Doffset

def parse(data):
    parse_hex_answers(data)


def grade(data):
  score, total = grade_hex_answers(data)
  data['score'] = score / total
