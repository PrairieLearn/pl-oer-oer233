from random import choice, randint

def generate(data):
    
    latencies = [10, 20, 30, 40, 50]

    wash = choice(latencies)
    dry = choice(latencies)
    fold = choice(latencies)
    latency = wash + dry + fold
    throughput_inverse = max(wash, dry, fold)

    data["params"]["wash"] = wash
    data["params"]["dry"] = dry
    data["params"]["fold"] = fold
    data["params"]["latency"] = "load of laundry washed"
    data["params"]["unit_name"] = "loads of laundry"
    data["params"]["units"] = "minutes"

    data["correct_answers"]["latency"] = latency
    data["correct_answers"]["throughput_inverse"] = throughput_inverse