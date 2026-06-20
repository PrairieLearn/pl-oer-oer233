import random
import string
import math


def generate(data):
    data["params"]["IF"] = "false"
    data["params"]["ID"] = "false"
    data["params"]["EX"] = "false"
    data["params"]["MEM"] = "false"
    data["params"]["WB"] = "false"

    comp2stage_dict = {
        "inst_mem": "IF",
        "reg_read": "ID",
        "alu": "EX",
        "data_mem": "MEM",
        "reg_write": "WB"
    }

    # Generate max latency
    max_latency = random.randint(8, 10)

    comp_name_list = ["inst_mem", "reg_read", "alu", "data_mem", "reg_write"]
    
    choices = {
        0: [(1, 2), (2, 3), (3, 4)],
        2: [(0, 1), (3, 4)],
        3: [(0, 1), (1, 2)]
    }

    max_comp_index = random.choice([0, 2, 3])
    small_indices = random.choice(choices[max_comp_index])
    
    max_comp = comp_name_list[max_comp_index]
    small_two = [comp_name_list[small_indices[0]], comp_name_list[small_indices[1]]]
    
    comp_name_list.remove(max_comp)
    comp_name_list.remove(small_two[0])
    comp_name_list.remove(small_two[1])

    big_two = comp_name_list

    data["params"][max_comp] = max_latency

    for i in range(2):
        data["params"][big_two[i]] = int(max_latency / 2 + 0.5) + i + 2

    for i in range(2):
        data["params"][small_two[i]] = int(max_latency / 2 + 0.5) - i
        data["params"][comp2stage_dict[small_two[i]]] = "true"

    return data
