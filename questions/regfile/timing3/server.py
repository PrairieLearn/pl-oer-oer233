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
    iters = 8
    w_en_vals = random.choices(["0", "1"], weights=[1, 4], k=iters)
    waddr_vals = random.choices(["0", "1", "2", "3"], k=iters)
    wdata_vals = random.choices(HEX_VALUES, k=iters)
    raddr_a_vals = random.choices(["0", "1", "2", "3"], k=iters)
    raddr_b_vals = random.choices(["0", "1", "2", "3"], k=iters)

    reg_data = random.choices(HEX_VALUES, k=4)
    for reg_idx, value in enumerate(reg_data):
        data["params"][f"reg{reg_idx}"] = value

    rdata_a = []
    rdata_b = []
    for idx in range(iters):
        rdata_a.append(reg_data[int(raddr_a_vals[idx])])
        rdata_b.append(reg_data[int(raddr_b_vals[idx])])

        if idx > 0 and (idx % 2) == 1 and idx != iters - 1 and w_en_vals[idx] == "1":
            reg_data[int(waddr_vals[idx])] = wdata_vals[idx]

    waddr_wave, waddr_data = _encode_bus(waddr_vals)
    wdata_wave, wdata_data = _encode_bus(wdata_vals)
    raddr_a_wave, raddr_a_data = _encode_bus(raddr_a_vals)
    raddr_b_wave, raddr_b_data = _encode_bus(raddr_b_vals)

    data["params"]["signals"] = [
        {"name": ["tspan", {"class": "h4"}, "clk"], "wave": "lP..", "editable": False},
        {"name": ["tspan", {"class": "h4"}, "w_en"], "wave": _encode_binary(w_en_vals), "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "success h4"}, "waddr"], "wave": waddr_wave, "data": waddr_data, "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "error h4"}, "wdata"], "wave": wdata_wave, "data": wdata_data, "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "success h4"}, "raddrA"], "wave": raddr_a_wave, "data": raddr_a_data, "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "success h4"}, "raddrB"], "wave": raddr_b_wave, "data": raddr_b_data, "period": 0.5, "editable": False},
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
