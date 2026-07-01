import random

HEX_VALUES = list("0123456789ABCDEF")

def _encode_binary(values):
    wave = [values[0]]
    for idx in range(1, len(values)):
        wave.append("." if values[idx] == values[idx - 1] else values[idx])
    return "".join(wave)


def _encode_bus(values):
    wave = ["="]
    data = [values[0]]
    for idx in range(1, len(values)):
        if values[idx] == values[idx - 1]:
            wave.append(".")
        else:
            wave.append("=")
            data.append(values[idx])
    return "".join(wave), data


def generate(data):
    wdata3 = random.choice(HEX_VALUES)
    wdata2 = random.choice(HEX_VALUES)
    wdata1 = random.choice(HEX_VALUES)
    wdata0 = random.choice(HEX_VALUES)

    iters = 8
    cycles = 4
    reset_vals = ["1"] + ["0"] * (iters - 1)
    waddr_vals = ["1", "1", "1", "0", "0", "1", "1", "1"]
    wdata_vals = [wdata3, wdata2, wdata2, wdata1, wdata1, wdata0, wdata0, wdata0]
    w_en_vals = ["1","1","1","1","1","0","0","0"]
    raddr_a_vals = ["1","1","1","0","0","1","1","0"]
    raddr_b_vals = ["0","0","1","1","1","0","0","0"]

    reg_data = ["0","0"]
    for reg_idx, value in enumerate(reg_data):
        data["params"][f"reg{reg_idx}"] = value

    rdata_a = []
    rdata_b = []
    reg0 = ["0"]
    reg1 = ["0"]
    for idx in range(iters):
        rdata_a.append(reg_data[int(raddr_a_vals[idx])])
        rdata_b.append(reg_data[int(raddr_b_vals[idx])])

        if idx > 0 and (idx % 2) == 1:
            if idx != iters - 1 and w_en_vals[idx] == "1":
                reg_data[int(waddr_vals[idx])] = wdata_vals[idx]

                if int(waddr_vals[idx]) == 0:
                    reg0.append(wdata_vals[idx])
                    reg1.append(reg1[idx//2])
                else:
                    reg0.append(reg0[idx//2])
                    reg1.append(wdata_vals[idx])

            elif idx != iters - 1:
                reg0.append(reg0[idx//2])
                reg1.append(reg1[idx//2])

    reg0_wave, reg0_data = _encode_bus(reg0)
    reg1_wave, reg1_data = _encode_bus(reg1)
    wdata_wave, wdata_data = _encode_bus(wdata_vals)

    data["params"]["signals"] = [
        {"name": ["tspan", {"class": "info h4"}, "clk"], "wave": "P...", "editable": False},
        {"name": ["tspan", {"class": "info h4"}, "reset"], "values": reset_vals, "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "success h4"}, "waddr"], "wave": _encode_binary(waddr_vals), "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "error h4"}, "wdata"], "wave": wdata_wave, "data": wdata_data, "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "info h4"}, "w_en"], "wave": _encode_binary(w_en_vals), "period": 0.5, "editable": False},
        {
            "name": ["tspan", {"class": "error h4"}, "reg0"],
            "values": reg0,
            "allowed_values": "hex",
            "period": 1,
            "editable": True,
        },
        {
            "name": ["tspan", {"class": "error h4"}, "reg1"],
            "values": reg1,
            "allowed_values": "hex",
            "period": 1,
            "editable": True,
        },
        {"name": ["tspan", {"class": "success h4"}, "raddrA"], "wave": _encode_binary(raddr_a_vals), "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "success h4"}, "raddrB"], "wave": _encode_binary(raddr_b_vals), "period": 0.5, "editable": False},
        {
            "name": ["tspan", {"class": "error h4"}, "rdataA"],
            "values": rdata_a,
            "allowed_values": "hex",
            "period": 0.5,
            "editable": True,
        },
        {
            "name": ["tspan", {"class": "error h4"}, "rdataB"],
            "values": rdata_b,
            "allowed_values": "hex",
            "period": 0.5,
            "editable": True,
        },
    ]

    return data
