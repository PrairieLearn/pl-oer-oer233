import random

def generate(data):
    while True:
        K = random.choice([128, 256, 1024])
        R, Cw = random.choice([(1, 2), (2, 1), (2, 2), (4, 1), (1, 4), (4, 2), (2, 4)])
        strip = 32 * K * 4 // 1024
        ctile = R * Cw * 32 * 32 * 4 // 1024
        subtotal = (R + Cw) * strip
        total = (R + Cw) * strip + ctile
        if total != 128:
            break
    data["params"].update(K=K, R=R, Cw=Cw, warps=R * Cw, rows=32 * R, cols=32 * Cw,
                          nstrips=R + Cw, ctile=ctile, subtotal=subtotal)
    fit = total <= 128
    data["params"]["fit_yes"] = "true" if fit else "false"
    data["params"]["fit_no"] = "false" if fit else "true"
    data["correct_answers"]["strip"] = strip
    data["correct_answers"]["total"] = total
