import json
import math
import random as rand

ARRAY_SPECS = {
    "num_entries": 38,
    "name": "myArray"
}

CACHE_SPECS_RAW = {
    "log2_associativity": 1,
    "log2_sets": 2,
    "numAddressBits": 16,
    "log2_block_width": 4
}

AVAILABLE_DATA_TYPES = {
    "char": 1,
    "int": 4,
    "float": 4,
    "double": 8
}

PENALTY_MULTIPLIER = 0.5


def generate(data):
    num_entries = ARRAY_SPECS["num_entries"]
    cache_specs = computeCacheSpecs()
    step_size = int(rand.randint(1, 10))
    data_type, data_size = rand.choice(list(AVAILABLE_DATA_TYPES.items()))
    array_specs = {
        "N": num_entries,
        "data_size": data_size,
        "step_size": step_size,
        "data_type": data_type,
        "name": ARRAY_SPECS["name"]
    }

    entries_per_block = cache_specs["block_width"] // data_size
    array_blocks = [array_block_str(i, entries_per_block, num_entries) for i in range(
        math.ceil(num_entries / entries_per_block))]
    array_specs["array_blocks"] = json.dumps(array_blocks)

    instructions = processArray(cache_specs, array_specs, array_blocks)
    # Process the instructions to be in a normal format.
    final_cache_state = determineCacheState(instructions, cache_specs)
    for set_i, cache_set in final_cache_state.items():
        for way, way_info in cache_set.items():
            cache_set[way] = cache_set[way]["contents"]

    data["params"]["cache_specs_rendering"] = cache_specs
    data["params"]["array_specs"] = array_specs
    data["params"]["cache_specs"] = json.dumps(cache_specs)
    data["correct_answers"]["cache"] = json.dumps(final_cache_state)

    # return data
    return data


def computeCacheSpecs():
    cache_specs = {}
    if CACHE_SPECS_RAW["log2_associativity"] == 0:
        cache_specs["associativity_display"] = "direct mapped"
    else:
        cache_specs["associativity_display"] = str(
            pow(2, CACHE_SPECS_RAW["log2_associativity"])) + "-way set associative"

    cache_specs["num_sets"] = pow(2, CACHE_SPECS_RAW["log2_sets"])
    cache_specs["block_width"] = pow(2, CACHE_SPECS_RAW["log2_block_width"])
    cache_specs["associativity"] = pow(
        2, CACHE_SPECS_RAW["log2_associativity"])
    return cache_specs


def array_block_str(i, entries_per_block, num_entries):
    block_start_i = i * entries_per_block
    return ARRAY_SPECS["name"] + "[" + str(block_start_i) + "] - " + ARRAY_SPECS["name"] + "[" + str(min(block_start_i + entries_per_block - 1, num_entries)) + "]"


def grade(data):
    correctly_filled = 0
    penalty_sets = 0    # sets supposed to be empty but student filled in

    num_sets = data["params"]["cache_specs_rendering"]["num_sets"]
    try:
        submitted_answer = json.loads(data["submitted_answers"]["cache"])
    except:
        # Empty or bad input from student
        data["score"] = 0
        return data
    correct_answer = json.loads(data["correct_answers"]["cache"])

    for set_index in range(num_sets):
        submitted_set = submitted_answer.get(str(set_index))
        correct_set = correct_answer.get(str(set_index))
        if correct_set is None:
            penalty_sets = penalty_sets + (1 if submitted_set is not None else 0)
        elif submitted_set == correct_set:
            correctly_filled = correctly_filled + 1

    num_filled_in = len(correct_answer.keys())
    penalty = 0
    earned = correctly_filled / num_filled_in
    if num_filled_in != num_sets:
        penalty = penalty_sets / (num_sets - num_filled_in)
    data["score"] = max(0, earned - (penalty * PENALTY_MULTIPLIER))
    return data



def processArray(cache_specs, array_specs, array_blocks):
    num_entries = array_specs["N"]
    step_size = array_specs["step_size"]
    num_sets = cache_specs["num_sets"]

    instructions = []   # Compute instructions and then toss it into the cache state determiner,
    # Arrays so small that performance isn't of concern
    for i in range(0, num_entries, step_size):
        instr = indexToInstruction(i, cache_specs, array_specs)
        instr["array_block"] = array_blocks[instr["tag"]
                                            * num_sets + instr["set_index"]]
        instructions.append(instr)
    return instructions


def indexToInstruction(i, cache_specs, array_specs):
    instr = {}
    data_size = array_specs["data_size"]
    block_width = cache_specs["block_width"]
    num_sets = cache_specs["num_sets"]

    address = i * data_size
    instr["offset"] = address % block_width
    temp = address // block_width
    instr["tag"] = temp // num_sets
    instr["set_index"] = temp % num_sets
    return instr


def determineCacheState(processedInstructions, cache_specs):
    lrus = [list(reversed(range(cache_specs["associativity"])))
            for y in range(cache_specs["num_sets"])]
    cache = {}

    for instruction in processedInstructions:
        set_index = instruction["set_index"]
        tag = instruction["tag"]
        array_block = instruction["array_block"]

        lru_stack = lrus[set_index]
        cache_set = cache.setdefault(set_index, {})

        most_recent_way = None
        for key, value in cache_set.items():
            if value["tag"] == tag:
                most_recent_way = key   # Most recently used is the way containing this tag
        if most_recent_way is None:
            # Not in cache yet, put contents in least recently used way, make it most recently used
            most_recent_way = lru_stack[-1]
            cache_set[most_recent_way] = {
                "tag": tag,
                "contents": array_block
            }

        # Set this way as most recently used
        lru_stack.insert(0, lru_stack.pop(lru_stack.index(most_recent_way)))

    # Format of answers: cache[SET_INDEX][WAY] contains tag at the WAY of set SET_INDEX
    return cache
