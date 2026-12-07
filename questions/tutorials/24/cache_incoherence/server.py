import random

# Two processors with private write-back, write-allocate caches and NO coherence protocol
# (like the incoherence example in tutorials/24_coherence/shared_memory.html).
# The caches are incoherent if, at any point, both caches hold a copy of the same
# variable with different values.

PROCS = [1, 2]


def simulate(ops, mem0):
    """Return a list of (p1 cache, p2 cache, memory, incoherent vars) after each op."""
    cache = {1: {}, 2: {}}
    mem = dict(mem0)
    trace = []
    for p, op, var, val in ops:
        if op == "LD":
            if var not in cache[p]:
                cache[p][var] = mem[var]          # miss: copy from memory
        else:
            cache[p][var] = val                   # write-allocate, write-back: memory unchanged
        bad = [v for v in sorted(mem) if v in cache[1] and v in cache[2] and cache[1][v] != cache[2][v]]
        trace.append((dict(cache[1]), dict(cache[2]), dict(mem), bad))
    return trace


def random_ops(variables, mem0):
    n = random.choice([3, 4, 4, 5])
    ops, latest = [], dict(mem0)
    for _ in range(n):
        p = random.choice(PROCS)
        var = random.choice(variables)
        if random.random() < 0.4:
            # store a value different from every value this variable has had, so a store always changes it
            used = {mem0[var], latest[var]} | {o[3] for o in ops if o[2] == var and o[1] == "ST"}
            val = random.choice([v for v in range(1, 11) if v not in used])
            ops.append((p, "ST", var, val))
            latest[var] = val
        else:
            ops.append((p, "LD", var, None))
    return ops


def generate(data):
    target = random.choice([True, False])          # 50/50 incoherent or not
    while True:
        variables = random.choice([["x"], ["x", "y"], ["x", "y"]])
        mem0 = dict(zip(variables, random.sample(range(1, 11), len(variables))))
        ops = random_ops(variables, mem0)
        if {o[0] for o in ops} != {1, 2} or not any(o[1] == "ST" for o in ops):
            continue                               # both processors act, and someone stores
        trace = simulate(ops, mem0)
        incoherent = any(t[3] for t in trace)
        if incoherent == target:
            break

    def op_text(op, var, val):
        return f"load <code>{var}</code>" if op == "LD" else f"store <code>{var} = {val}</code>"

    rows = ""
    for k, (p, op, var, val) in enumerate(ops, 1):
        cells = [op_text(op, var, val) if q == p else "" for q in PROCS]
        rows += f"<tr><td>{k}</td><td>{cells[0]}</td><td>{cells[1]}</td></tr>"
    data["params"]["ops_table"] = rows

    if len(variables) == 1:
        data["params"]["initial"] = f"Initially, main memory holds <code>x = {mem0['x']}</code>, and both caches are empty."
    else:
        data["params"]["initial"] = (f"Initially, main memory holds <code>x = {mem0['x']}</code> and <code>y = {mem0['y']}</code>, "
                                     f"and both caches are empty. Variables <code>x</code> and <code>y</code> are in different cache blocks.")

    # memory contents for the figure (one or two variables)
    data["params"]["mem_text"] = "   ".join(f"{v}: {mem0[v]}" for v in variables)

    data["params"]["yes"] = "true" if incoherent else "false"
    data["params"]["no"] = "false" if incoherent else "true"

    def contents(c):
        return ", ".join(f"<code>{v}: {c[v]}</code>" for v in sorted(c)) or "(empty)"

    trow = ""
    first = None
    for k, ((p, op, var, val), (c1, c2, mem, bad)) in enumerate(zip(ops, trace), 1):
        note = ""
        if bad:
            note = "<b>Incoherent:</b> " + "; ".join(
                f"P1 has <code>{v} = {c1[v]}</code> but P2 has <code>{v} = {c2[v]}</code>" for v in bad)
            first = first or (k, bad[0], c1[bad[0]], c2[bad[0]])
        trow += (f"<tr><td>{k}</td><td>P{p}: {op_text(op, var, val)}</td><td>{contents(c1)}</td>"
                 f"<td>{contents(c2)}</td><td>{contents(mem)}</td><td>{note}</td></tr>")
    data["params"]["trace_table"] = trow

    if incoherent:
        k, v, a, b = first
        data["params"]["summary"] = (f"<b>Yes.</b> After operation {k}, both caches hold a copy of <code>{v}</code>, "
                                     f"but P1's copy is {a} and P2's copy is {b}. The copies are out of sync.")
    else:
        data["params"]["summary"] = ("<b>No.</b> Whenever both caches hold a copy of the same variable, the copies have "
                                     "the same value. A variable stored by one processor is never accessed by the other.")
