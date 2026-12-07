import random

def generate(data):
    M = random.choice([256, 512, 2048])
    N = random.choice([256, 512, 2048])
    K = random.choice([256, 512, 1024])
    float_size = random.choice([4, 8])
    type = 'float'
    if float_size == 8:
        type = 'double'
    data["params"].update(M=M, N=N, K=K, float_size=float_size, type=type)

    a_prefix = 'K'
    a_size = M * K * float_size // 1024
    if a_size > 1024:
        a_size = a_size // 1024
        a_prefix = 'M'
    b_prefix = 'K'
    b_size = K * N * float_size // 1024
    if b_size > 1024:
        b_size = b_size // 1024
        b_prefix = 'M'
    c_prefix = 'K'
    c_size = M * N * float_size // 1024
    if c_size > 1024:
        c_size = c_size // 1024
        c_prefix = 'M'

    data["params"].update(a_prefix=a_prefix, b_prefix=b_prefix, c_prefix=c_prefix)

    data["correct_answers"]["a"] = a_size
    data["correct_answers"]["b"] = b_size
    data["correct_answers"]["c"] = c_size
