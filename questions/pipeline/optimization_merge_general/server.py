import random
import string
import math


def generate(data):
    '''
    1. Choose number of stages [3, 7]
    2. Randomly assign these split-up components into stages such that they equal num_stages
    3. Select a stage to have the max latency
    4. Generate a large latency
    5. Pick two stages to make <= the max latency combined
    6. Make both thoe stages merging true
    7. Ensure that extraneous stages have marked "DO NOT SELECT" for bug-fixing
    '''
    MIN_STAGES = 3
    MAX_STAGES = 7

    NUM_STAGES =  random.choice([3, 4, 6, 7])
    
    data["params"]["num_stages"] = NUM_STAGES

    for i in range(1, MAX_STAGES+1):
        data['params']['stage' + str(i) + '_text'] = ("stage " + str(i)) if i <= NUM_STAGES else "N/A"
        data['params']['stage' + str(i)] = "false"

    comp_name_list = ["inst_mem", "reg_read", "alu", "data_mem", "reg_write"]

    val1 = "_val_1"
    val2 = "_val_2"

    stage1 = "_stage_1"
    stage2 = "_stage_2"

    component_latencies = []
    component_stages = []

    for comp_name in comp_name_list:
        component_latencies.append(comp_name + val1)
        component_latencies.append(comp_name + val2)

        component_stages.append(comp_name + stage1)
        component_stages.append(comp_name + stage2)

    # Pick the first pipeline stage that we merge
    merge_stage_1 = random.randint(2, NUM_STAGES-1)

    # Pick the second pipeline stage that we merge
    merge_stage_2 = random.choice([merge_stage_1-1, merge_stage_1+1])

    # Pick the max_latency stage
    max_latency_choices = [i for i in range(1, NUM_STAGES+1)]
    max_latency_choices.remove(merge_stage_1)
    max_latency_choices.remove(merge_stage_2)

    max_latency_stage = random.choice(max_latency_choices)

    # Generate max latency 
    max_latency = random.randint(18, 20)

    # Set the stages to the thingies
    stage_latencies = {}

    stage_latencies[max_latency_stage] = max_latency

    stage_latencies[merge_stage_1] = max_latency // 2
    stage_latencies[merge_stage_2] = max_latency - (max_latency // 2)

    for i in range(1, NUM_STAGES+1):
        if i not in stage_latencies.keys():
            stage_latencies[i] = random.randint(11, max_latency - 3)

    # Set answers
    stage_correctness = {}

    for i in range(1, NUM_STAGES+1):
        stage_correctness[i] = "false"

    stage_correctness[merge_stage_1] = "true"
    stage_correctness[merge_stage_2] = "true"

    # Randomly assign stages and latencies to components
    curr_stage = 1

    stage_components = {}

    for i in range(1, NUM_STAGES+1):
        stage_components[i] = []

    # There's probably a smarter way of doing such things
    for i in range(len(component_stages)):
        data['params'][component_stages[i]] = curr_stage

        stage_components[curr_stage].append(component_latencies[i])
        
        if curr_stage != NUM_STAGES and len(component_stages) - i == MAX_STAGES - curr_stage:
            curr_stage += 1
            data['params'][component_stages[i]] = curr_stage

            stage_components[curr_stage-1].remove(component_latencies[i])
            stage_components[curr_stage].append(component_latencies[i])

        elif curr_stage != NUM_STAGES:
            curr_stage = random.choice([curr_stage, curr_stage+1])

    for i in range(1, NUM_STAGES+1):
        stage_comps = stage_components[i]
        stage_latency = stage_latencies[i]

        latency_left = stage_latency

        for i in range(len(stage_comps)):
            if i == len(stage_comps)-1:
                data['params'][stage_comps[i]] = latency_left
            else:
                latency = random.randint(1, latency_left // (len(stage_comps)-i))
                data['params'][stage_comps[i]] = latency
                latency_left -= latency

    # Set up the answers using mustache.html
    data['params']['answers'] = []  

    for i in range(1, NUM_STAGES+1):
        data['params']['answers'].append({ "stage_name" : { "is_correct": stage_correctness[i], "num": "Stage " + str(i) }})

    return data
