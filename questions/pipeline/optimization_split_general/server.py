import random
import string
import math


def generate(data):
    
    # Generate random number of stages
    num_stages = random.randint(3,7)
    num_comps = 5
    
    # stage_assign[i] is the state that component i is assigned to
    stage_assign = [0,0,0,0,0]
    
    # stages[i] is the number of components in stage i
    stages = [0,0,0,0,0]
    
    # Generate component latencies
    inst_mem = random.randint(2, 10)
    reg_read = random.randint(1, 5)
    alu = random.randint(2, 10)
    reg_write = random.randint(1, 5)
    data_mem = random.randint(2, 10)
    comp_list = [inst_mem, reg_read, alu, data_mem, reg_write]
    
    idx2compstr = ["inst_mem", "reg_read", "alu", "data_mem", "reg_write"]
    
    if num_stages <= 5:
        comps_left = 5
        stages_left = num_stages
        for i in range(num_stages-1):
            stages[i] = random.randint(1, comps_left-stages_left+1)
            comps_left -= stages[i]
            stages_left -= 1
        stages[num_stages-1] = comps_left
        
        # Add latencies of individual components to get latencies of stages and convert stages to stage_assign
        stage_latencies = [0,0,0,0,0]
        curr_stage = 0
        curr_comp = 0
        for curr_stage in range(num_stages):
            for i in range(stages[curr_stage]):
                stage_assign[curr_comp] = curr_stage
                stage_latencies[curr_stage] += comp_list[curr_comp]
                curr_comp += 1
            curr_stage += 1
    
        data["params"]["num_stages"] = num_stages
        
        data["params"]["inst_mem_s"] = stage_assign[0] + 1
        data["params"]["reg_read_s"] = stage_assign[1] + 1 
        data["params"]["alu_s"] = stage_assign[2] + 1
        data["params"]["data_mem_s"] = stage_assign[3] + 1
        data["params"]["reg_write_s"] = stage_assign[4] + 1
        
        # Find the stage with max latency
        index, max_val = -1, -1
        for i in range(len(stage_latencies)):
            if stage_latencies[i] > max_val:
                index, max_val = i, stage_latencies[i]
        target = "stage" + str(index)
        
        # Add 1 latency to all components in the stage with max latency to avoid two stages having max latency
        for comp in range(5):
            if stage_assign[comp] == index:
                comp_list[comp] += 1
                stage_latencies[index] += 1
        
        # Assign component labels to stage diagrams
        data["params"]["list"] = []
        for stage in range(num_stages):
            data["params"]["list"].append({"stage":
                {
                    "is_not_last": True if stage < num_stages-1 else False, 
                    "comps":[{"comp": idx2compstr[idx]} for idx in range(5) if stage_assign[idx] == stage]
                }
            })
    
    else: # 6 or 7 stages
        if num_stages == 6:
            split_comps = [random.randint(0,num_comps-1)] # choose which component to split
            for curr_comp in range(num_comps):
                if curr_comp > split_comps[0]:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp + 2)
                elif curr_comp == split_comps[0]:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp+1) + "," + str(curr_comp + 2)
                else:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp+1)
            
        if num_stages == 7:
            split_comp = random.randint(0,num_comps-2)
            split_comp2 = random.randint(split_comp+1,num_comps-1) # choose which component to split
            split_comps = [split_comp, split_comp2]
            for curr_comp in range(num_comps):
                if curr_comp == split_comps[0]:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp+1) + "," + str(curr_comp + 2)
                elif curr_comp == split_comps[1]:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp+2) + "," + str(curr_comp + 3)
                elif curr_comp > split_comps[1]:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp + 3)
                elif curr_comp > split_comps[0]:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp + 2)
                else:
                    data["params"][idx2compstr[curr_comp]+"_s"] = str(curr_comp+1)
        comp_without_splitted = [i for i in range(num_comps) if i not in split_comps]
        
        index, max_latency = -1, -1
        for i in comp_without_splitted:
            if comp_list[i] > max_latency:
                index, max_latency = i, comp_list[i]
            elif comp_list[i] == max_latency and comp_list[i] > 1:
                comp_list[i] -= 1
        # Make sure none of the split components have max latency (for easy solution calculation)
        for split_comp in split_comps:
            comp_list[split_comp] = (max_latency-1)*2 if comp_list[split_comp]*2 >= max_latency else comp_list[split_comp]
            if index > split_comp:
                index += 1
        target = "stage" + str(index)

        # Dynamically generate labels for diagram     
        data["params"]["list"] = []
        for stage in range(num_stages):
            comp_idx = stage
            if num_stages == 7 and stage > split_comps[1]+1:
                comp_idx -= 2 
            elif stage > split_comps[0]:
                comp_idx -= 1  
            data["params"]["list"].append({"stage":
                {
                    "is_not_last": True if stage < num_stages-1 else False, 
                    "comps":[{"comp": idx2compstr[comp_idx]}]
                }
            })
            
    data["params"]["inst_mem"] = comp_list[0]
    data["params"]["reg_read"] = comp_list[1]
    data["params"]["alu"] = comp_list[2]
    data["params"]["data_mem"] = comp_list[3]
    data["params"]["reg_write"] = comp_list[4]
    
    data["params"]["num_stages"] = num_stages
    # Dynamically generate answer choice
    data["params"]["answers"] = []
    for stage in range(num_stages):
        data["params"]["answers"].append({"stage_name": { "is_correct": "true" if stage == index else "false" , "num": "Stage " + str(stage+1)}})
        
    # The data structure of "answers" and "list" as reference
    # data["params"]["answers"] = [
    #     { "stage_name": { "is_correct": "false" , "num": 1}},
    #     { "stage_name": { "is_correct": "false" , "num": 2}},
    #     { "stage_name": { "is_correct": "false" , "num": 3}},
    #     { "stage_name": { "is_correct": "false" , "num": 4}},
    #     { "stage_name": { "is_correct": "false" , "num": 5}},
        
    # ]
    # data["params"]["list"] = [
    #     {"stage": {
    #         "is_last": "false"
    #         ,"comps":[
    #             {"stage_num": "Stage 1"},
    #             {"comp": "alu"},
    #             {"comp": "alu1"},
    #             {"comp": "alu3"},
    #         ]}
    #     },
    #     {"stage": [
    #             {"stage_num": "Stage 2"},
    #             {"comp": "alu"},
    #             {"comp": "alu0"},
    #             {"comp": "alu3"},
    #         ]
    #     }
    # ]

    return data
