import random
import string
import math


def generate(data):

    # Generate component latencies
    inst_mem = random.randint(2, 10)
    reg_read = random.randint(1, 5)
    alu = random.randint(2, 10)
    reg_write = random.randint(1, 5)
    data_mem = random.randint(2, 10)

    data["params"]["inst_mem"] = inst_mem
    data["params"]["reg_read"] = reg_read
    data["params"]["alu"] = alu
    data["params"]["data_mem"] = data_mem
    data["params"]["reg_write"] = reg_write

    target = random.choice(["inst_mem", "alu", "data_mem"])

    comp2stage_dict = {
        "inst_mem": "IF",
        "reg_read": "ID",
        "alu": "EX",
        "data_mem": "MEM",
        "reg_write": "WB"
    }

    data["params"]["IF"] = "false"
    data["params"]["ID"] = "false"
    data["params"]["EX"] = "false"
    data["params"]["MEM"] = "false"
    data["params"]["WB"] = "false"

    comp_list = [inst_mem, reg_read, alu, reg_write, data_mem]
    comp_list.remove(data["params"][target])
    max_latency = max(comp_list)

    data["params"][target] = max_latency * 2
    data["params"][comp2stage_dict[target]] = "true"

    return data
