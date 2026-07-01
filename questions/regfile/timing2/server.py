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
    iters = 12
    reset_vals = ["1"] + ["0"] * (iters - 1)
    w_en_vals = random.choices(["0", "1"], weights=[1, 4], k=iters)
    waddr_vals = random.choices(["0", "1", "2", "3"], k=iters)
    wdata_vals = random.choices(HEX_VALUES, k=iters)

    reg_data = ["0", "0", "0", "0"]
    reg_history = [[value] for value in reg_data]

    for idx in range(1, iters):
        if (idx % 2) == 1 and idx != iters - 1:
            if w_en_vals[idx] == "1":
                reg_data[int(waddr_vals[idx])] = wdata_vals[idx]
            for reg_idx, value in enumerate(reg_data):
                reg_history[reg_idx].append(value)

    waddr_wave, waddr_data = _encode_bus(waddr_vals)
    wdata_wave, wdata_data = _encode_bus(wdata_vals)
    answer_len = len(reg_history[0])

    data["params"]["signals"] = [
        {"name": ["tspan", {"class": "h4"}, " clk"], "wave": "P.....", "editable": False},
        {"name": ["tspan", {"class": "h4"}, " reset"], "values": reset_vals, "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "h4"}, " w_en"], "wave": _encode_binary(w_en_vals), "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "success h4"}, " waddr"], "wave": waddr_wave, "data": waddr_data, "period": 0.5, "editable": False},
        {"name": ["tspan", {"class": "error h4"}, " wdata"], "wave": wdata_wave, "data": wdata_data, "period": 0.5, "editable": False},
    ]

    for reg_idx, answers in enumerate(reg_history):
        data["params"]["signals"].append({
            "name": ["tspan", {"class": "error h4"}, f"reg{reg_idx}"],
            "values": answers,
            "allowed_values": HEX_VALUES,
            "editable": True,
        })

    return data