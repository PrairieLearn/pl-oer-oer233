import random

def generate(data):
    pairs = []
    kinds = ["row", "col", "none"]
    random.shuffle(kinds)
    for kind in kinds:
        while True:
            r1, c1, r2, c2 = (random.randrange(8) for _ in range(4))
            if kind == "row":
                r2 = r1
            elif kind == "col":
                c2 = c1
            if (r1, c1) == (r2, c2):
                continue
            if kind == "none" and (r1 == r2 or c1 == c2):
                continue
            if any(p[:4] == (r1, c1, r2, c2) for p in pairs):
                continue
            break
        pairs.append((r1, c1, r2, c2, kind))
    for n, (r1, c1, r2, c2, kind) in enumerate(pairs):
        data["params"][f"p{n}"] = f"<code>C[{r1}][{c1}]</code> and <code>C[{r2}][{c2}]</code>"
        data["params"][f"k{n}"] = kind
