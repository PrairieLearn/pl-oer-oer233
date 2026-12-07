"""Randomized retrieval-practice check generated from the same spec as the docs.

Reads serverFilesCourse/spimbot/spimbot_spec_fa26.json (pushed by docs/pl/sync-to-course.sh), so when the
spec changes (field layout, map size, interrupt masks) this question follows.
"""

import json
import os
import random

# (owner, trail, wall, home) combinations the simulator can produce
TILE_KINDS = [
    (1, 0, 0, 0),  # my territory
    (2, 0, 0, 0),  # their territory
    (2, 1, 0, 0),  # their territory with my wet paint on it
    (1, 2, 0, 0),  # my territory with their wet paint on it
    (0, 2, 0, 0),  # no-man's land with their wet paint
    (0, 1, 0, 0),  # no-man's land with my wet paint
    (0, 0, 0, 0),  # no-man's land
    (1, 0, 0, 1),  # my home base
    (2, 0, 0, 1),  # their home base
    (0, 0, 1, 0),  # wall
]


def _spec(data):
    path = os.path.join(data["options"]["server_files_course_path"], "spimbot", "spimbot_spec_fa26.json")
    with open(path) as f:
        return json.load(f)


def generate(data):
    spec = _spec(data)
    f = {fd["name"]: fd for fd in spec["bitfields"]["tile_t"]["fields"]}
    owner, trail, wall, home = random.choice(TILE_KINDS)
    byte = (owner << f["OWNER"]["lo"]) | (trail << f["TRAIL"]["lo"]) | (wall << f["WALL"]["lo"]) | (home << f["HOME"]["lo"])
    p = data["params"]
    p["tile_hex"] = f"0x{byte:02x}"
    for i, name in enumerate(["nobody", "me", "them"]):
        p[f"owner_{name}"] = "true" if owner == i else "false"
    for i, name in enumerate(["none", "mine", "theirs"]):
        p[f"trail_{name}"] = "true" if trail == i else "false"

    n = spec["constants"]["map"]["tiles"]
    base = 0x10010000 + 4 * random.randint(0, 511)
    x, y = random.randrange(n), random.randrange(n)
    p.update(base=f"0x{base:08x}", x=x, y=y, n=n, map_bytes=n * n)
    data["correct_answers"]["addr"] = base + y * n + x

    a, b = random.sample(spec["interrupts"], 2)
    p.update(int_a=a["name"], int_b=b["name"])
    data["correct_answers"]["status"] = a["mask"] | b["mask"] | 1
