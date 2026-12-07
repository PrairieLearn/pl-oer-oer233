import random
import string
import math
import numpy as np


def generate(data):
    mips = [
        "  sub $t0, $t1, $t2\n  add $t4, $t0, $t1\n  sw  $t1, 0($t2)",
        "  sub $t0, $t1, $t2\n  lw  $t0, 0($t1)\n  lw  $t1, 0($t2)",
        "  sub $t0, $t1, $t2\n  lw  $t0, 0($t1)\n  lw  $t1, 0($t0)",
        "  sub $t1, $t0, $t2\n  lw  $t0, 0($t1)\n  lw  $t0, 0($t2)",
        "  sub $t1, $t0, $t2\n  lw  $t0, 0($t1)\n  sw  $t0, 0($t2)",
        "  sub $t0, $t1, $t2\n  lw  $t0, 0($t1)\n  add $t1, $t0, $t1",
        "  lw  $t0, 0($t1)\n  sub $t1, $t0, $t2\n  add $t1, $t0, $t1",
        "  lw  $t0, 0($t1)\n  lw  $t2, 0($t0)\n  add $t1, $t0, $t1",
    ]
    index = random.randint(0, len(mips) - 1)
    correct0 = [
        [False, False, False, True],
        [False, False, False, True],
        [False, False, True, False],
        [False, False, False, True],
        [False, False, False, True],
        [False, False, True, False],
        [False, True, False, False],
        [False, True, False, False],
    ]
    final = correct0[index]
    for i in range(len(final)):
        str1 = "answer" + str(i + 1)
        data["params"][str1] = final[i]
    data["params"]['mips'] = mips[index]

    return data
