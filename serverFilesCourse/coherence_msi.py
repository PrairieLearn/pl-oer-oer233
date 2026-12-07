"""Shared code for the MSI cache coherence questions (questions/coherence/*).

Each question shows two processors (P1, P2) with private caches and main memory on a
shared bus, holding three blocks A, B, and C. The states and values are randomized, but
every configuration obeys the MSI invariant ("single writer or multiple readers"):

    per block, the legal (P1, P2) states are
    (M, I), (I, M), (S, S), (S, I), (I, S), (I, I)

and every configuration contains at least one Modified, one Shared, and one Invalid
copy, so GETS, GETX, and UPGRADE could each occur depending on what a processor does.

The figure is a background image (shapes only) with all text placed on top using
pl-overlay, so the text can be selected and read by screen readers. The question's
question.html provides the <pl-overlay> and <pl-background>; this module supplies the
<pl-location> elements in data["params"]["figure"].

Usage in a question's server.py:

    import coherence_msi

    def generate(data):
        coherence_msi.generate(data, "load")    # or "store" or "resp"
"""
import random

BLOCKS = ["A", "B", "C"]
PROCS = [1, 2]
LEGAL = [("M", "I"), ("I", "M"), ("S", "S"), ("S", "I"), ("I", "S"), ("I", "I")]
MAX_VALUE = 10

STATE_NAME = {"M": "Modified", "S": "Shared", "I": "Invalid"}
STATE_FILL = {"M": "#f9d5d3", "S": "#d6eaf8", "I": "#eeeeee"}


# ---------------------------------------------------------------- states
def random_state():
    """Return {block: {"mem": v, 1: (state, value or None), 2: (state, value or None)}}."""
    while True:
        cfg = {}
        for blk in BLOCKS:
            s1, s2 = random.choice(LEGAL)
            mem = random.randint(1, MAX_VALUE)
            dirty = random.choice([v for v in range(1, MAX_VALUE + 1) if v != mem])

            def copy(st):
                return (st, {"M": dirty, "S": mem, "I": None}[st])

            cfg[blk] = {"mem": mem, 1: copy(s1), 2: copy(s2)}
        states = {cfg[b][p][0] for b in BLOCKS for p in PROCS}
        if states == {"M", "S", "I"}:
            return cfg


def is_legal(cfg):
    """Check the MSI invariant and the values (used by tests)."""
    for blk in BLOCKS:
        (s1, v1), (s2, v2) = cfg[blk][1], cfg[blk][2]
        if (s1, s2) not in LEGAL:
            return False
        for st, v in ((s1, v1), (s2, v2)):
            if st == "S" and v != cfg[blk]["mem"]:
                return False
            if st == "I" and v is not None:
                return False
            if v is not None and not 1 <= v <= MAX_VALUE:
                return False
    return True


# ---------------------------------------------------------------- answers
def load_action(st):
    return {"I": "GETS", "S": "NONE", "M": "NONE"}[st]


def store_action(st):
    return {"I": "GETX", "S": "UPGRADE", "M": "NONE"}[st]


def response_action(p1_state, request):
    """P1's response when it snoops P2's GETS or GETX for a block."""
    if p1_state == "M":
        return "DOWN&SRC" if request == "GETS" else "INV&SRC"
    if p1_state == "S":
        return "NONE" if request == "GETS" else "INV"
    return "NONE"


def load_explanation(p, blk, st):
    if st == "I":
        return (f"Processor {p}'s copy of {blk} is Invalid, so it needs to request a Shared copy "
                f"with GETS to get read permission.")
    if st == "S":
        return f"Processor {p} already has {blk} in the Shared state, which grants read permission."
    return f"Processor {p} already has {blk} in the Modified state, which grants read and write permission."


def store_explanation(p, blk, st):
    if st == "I":
        return (f"Processor {p}'s copy of {blk} is Invalid, so it needs to request an exclusive copy "
                f"(Modified state) with GETX to get write permission.")
    if st == "S":
        return (f"Processor {p} has {blk} in the Shared state, which grants read permission, but it needs "
                f"write permission, so it sends UPGRADE.")
    return f"Processor {p} already has {blk} in the Modified state, which grants read and write permission."


def response_explanation(blk, p1_state, request):
    if p1_state == "M" and request == "GETS":
        return ("Processor 1 has the up-to-date version of the block, so it sources the data to Processor 2 "
                "and writes it back to memory. Since Processor 2 needs a read-only copy, Processor 1 "
                "downgrades its copy to Shared.")
    if p1_state == "M":
        return ("Processor 1 has the up-to-date version of the block, so it sources the data to Processor 2. "
                "Since Processor 2 needs an exclusive copy, Processor 1 invalidates its copy.")
    if p1_state == "S" and request == "GETS":
        return "Since Processor 2 only wants a read-only copy, Processor 1 can keep its Shared copy."
    if p1_state == "S":
        return "Since Processor 2 wants an exclusive copy of the block, Processor 1 has to invalidate its Shared copy."
    return f"Processor 1's copy of {blk} is Invalid, so it has nothing to do."


# ---------------------------------------------------------------- question generators
def _pick(cfg, match):
    """All (proc, block) pairs whose state satisfies match(proc, block, state)."""
    return [(p, b) for p in PROCS for b in BLOCKS if match(p, b, cfg[b][p][0])]


def make_load():
    target = random.choice(["GETS", "NONE"])
    while True:
        cfg = random_state()
        pairs = _pick(cfg, lambda p, b, st: load_action(st) == target)
        if pairs:
            p, b = random.choice(pairs)
            st = cfg[b][p][0]
            return cfg, f"Processor {p} loads {b}", load_action(st), load_explanation(p, b, st)


def make_store():
    target = random.choice(["GETX", "UPGRADE", "NONE"])
    while True:
        cfg = random_state()
        pairs = _pick(cfg, lambda p, b, st: store_action(st) == target)
        if pairs:
            p, b = random.choice(pairs)
            st = cfg[b][p][0]
            return cfg, f"Processor {p} stores {b}", store_action(st), store_explanation(p, b, st)


def make_resp():
    target = random.choice(["DOWN&SRC", "INV&SRC", "INV", "NONE"])
    while True:
        cfg = random_state()
        # P2 only sends GETS or GETX for a block it doesn't have (Invalid in P2's cache)
        options = [(b, req) for b in BLOCKS for req in ("GETS", "GETX")
                   if cfg[b][2][0] == "I" and response_action(cfg[b][1][0], req) == target]
        if options:
            b, req = random.choice(options)
            st = cfg[b][1][0]
            return cfg, f"{req} for {b}", response_action(st, req), response_explanation(b, st, req)


ANSWERS = {
    "load": [("GETS", "GETS"), ("GETX", "GETX"), ("UPGRADE", "UPGRADE"), ("NONE", "No coherence action")],
    "store": [("GETS", "GETS"), ("GETX", "GETX"), ("UPGRADE", "UPGRADE"), ("NONE", "No coherence action")],
    "resp": [
        ("INV", "Invalidates its copy of the cache block"),
        ("INV&SRC", 'Invalidates its copy of the cache block and sends ("sources") the data to Processor 2'),
        ("DOWN", "Sets its copy of the cache block to the Shared state"),
        ("DOWN&SRC", "Sets its copy of the cache block to the Shared state, sends the data to Processor 2, and writes back"),
        ("NONE", "Does nothing"),
    ],
}
MAKERS = {"load": make_load, "store": make_store, "resp": make_resp}


def mcq_html(kind, correct):
    rows = "\n".join(f'    <pl-answer correct="{"true" if key == correct else "false"}">{text}</pl-answer>'
                     for key, text in ANSWERS[kind])
    return f'<pl-multiple-choice answers-name="mcq" weight="1" order="fixed">\n{rows}\n</pl-multiple-choice>'


# ---------------------------------------------------------------- figure (pl-location elements)
FIG_W, FIG_H = 680, 312
CACHE_X = {1: 20, 2: 260}
PROC_CX = {1: 130, 2: 370}
ROW_Y = [134, 172, 210]
MEM_CX = 585

MONO = "font-family:Consolas, 'DejaVu Sans Mono', monospace; white-space:pre;"
STYLE = {
    "proc": "font-size:20px; font-weight:bold;",
    "label": "font-size:17px; color:#555; white-space:nowrap;",
    "small": "font-size:14px; color:#555; white-space:nowrap;",
    "title": "font-size:17px; font-weight:bold; white-space:nowrap;",
    "value": "font-size:19px; font-weight:bold; " + MONO,
    "invalid": "font-size:19px; font-weight:bold; color:#888; " + MONO,
}


def _loc(x, y, inner):
    return f'<pl-location left="{x:g}" top="{y:g}">{inner}</pl-location>'


def _span(kind, text):
    return f'<span style="{STYLE[kind]}">{text}</span>'


def _badge(st):
    style = ("display:inline-block; box-sizing:border-box; width:96px; height:32px; line-height:30px; "
             f"text-align:center; border:1px solid #222; background:{STATE_FILL[st]}; "
             "font-size:17px; font-weight:bold; white-space:nowrap;")
    return f'<span style="{style}">{STATE_NAME[st]}</span>'


def figure_html(cfg):
    out = []
    for p in PROCS:
        x = CACHE_X[p]
        out.append(_loc(PROC_CX[p], 46, _span("proc", f"P{p}")))
        out.append(_loc(x + 34, 108, _span("label", "cache")))
        for blk, y in zip(BLOCKS, ROW_Y):
            st, val = cfg[blk][p]
            text = f"{blk}: {val:>2}" if val is not None else f"{blk}:  -"
            out.append(_loc(x + 58, y, _span("value" if val is not None else "invalid", text)))
            out.append(_loc(x + 158, y, _badge(st)))
    out.append(_loc(MEM_CX, 62, _span("title", "Main memory")))
    for blk, y in zip(BLOCKS, ROW_Y):
        out.append(_loc(MEM_CX, y, _span("value", f"{blk}: {cfg[blk]['mem']:>2}")))
    out.append(_loc(62, 294, _span("small", "shared bus")))
    return "\n".join(out)


# ---------------------------------------------------------------- entry point
def generate(data, kind):
    # Seed explicitly from this variant's seed so every variant is different and reproducible,
    # without relying on the state of the global random generator when this module is called.
    if "variant_seed" in data:
        random.seed(f"{kind}-{data['variant_seed']}")
    cfg, prompt, correct, explanation = MAKERS[kind]()
    data["params"]["prompt"] = prompt
    data["params"]["explanation"] = explanation
    data["params"]["element"] = mcq_html(kind, correct)
    data["params"]["figure"] = figure_html(cfg)
