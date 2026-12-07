import random

def generate(data):
    K = random.choice([256, 1024, 2048])
    R, Cw = random.choice([(4, 1), (6, 2), (8, 2), (2, 8), (2, 2), (8, 1), (8, 4)])
    ws = (R * Cw + R + Cw) * 4
    pf = ws + (R + Cw) * 4
    data["params"].update(K=K, R=R, Cw=Cw, warps=R * Cw, ctiles=R * Cw, rows=32 * R, cols=32 * Cw,
                          ckb=R * Cw * 4, akb=R * 4, bkb=Cw * 4, pfkb=(R + Cw) * 4)
    for name, v in (("fit", ws), ("pffit", pf)):
        ok = v <= 128
        data["params"][name + "_yes"] = "true" if ok else "false"
        data["params"][name + "_no"] = "false" if ok else "true"
        data["params"][name + "_word"] = "fits" if ok else "does not fit"
    data["correct_answers"]["steps"] = K // 32
    data["correct_answers"]["ws"] = ws
    data["correct_answers"]["pf"] = pf
