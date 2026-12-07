import math
import random


def fmt(x):
    return f"{x:,.2f}".rstrip("0").rstrip(".")


def generate(data):
    M = random.choice([512, 1024, 2048, 4096])
    N = random.choice([512, 1024, 2048, 4096])
    K = random.choice([256, 512, 1024])
    cpu_cores = random.choice([4, 6, 8, 16])
    lanes = random.choice([4, 8, 16])
    f_cpu = random.choice([3.0, 3.5, 4.0, 5.0])        # GHz
    gpu_cores = random.choice([3072, 4608, 5120, 7680, 10240, 16384])
    f_gpu = random.choice([1.5, 2.0, 2.5])             # GHz

    macs = M * N * K
    cpu_cycles = macs / (cpu_cores * lanes)
    cpu_us = cpu_cycles / (f_cpu * 1e3)               # cycles / (GHz * 1000) = microseconds
    rounds = math.ceil(M * N / gpu_cores)
    gpu_cycles = rounds * K
    gpu_us = gpu_cycles / (f_gpu * 1e3)

    data["params"].update(
        M=M, N=N, K=K, cpu_cores=cpu_cores, lanes=lanes, f_cpu=fmt(f_cpu),
        gpu_cores=f"{gpu_cores:,}", f_gpu=fmt(f_gpu),
        macs=f"{macs:,}", cpu_rate=cpu_cores * lanes, cpu_cycles=f"{cpu_cycles:,.0f}",
        threads=f"{M * N:,}", ratio=fmt(M * N / gpu_cores), gpu_cycles=f"{gpu_cycles:,}",
        cpu_us_s=fmt(cpu_us), gpu_us_s=fmt(gpu_us), speedup_s=fmt(cpu_us / gpu_us),
    )
    data["correct_answers"]["cpu_us"] = cpu_us
    data["correct_answers"]["rounds"] = rounds
    data["correct_answers"]["gpu_us"] = gpu_us
    data["correct_answers"]["speedup"] = cpu_us / gpu_us
