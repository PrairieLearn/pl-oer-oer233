import random

def generate(data):
    N = 1 #number of loop iterations
    hasForward = random.randint(0,1) #does the pipeline have forwarding (0 = no forwarding, 1 = forwarding)
    selPerformance = random.randint(0,2) #select performance metric (0 = instructions, 1 = stalls, 2 = flushes)
#    selPerformance = 0
    br_percent = random.randint(1,9)*10 #percent chance that branches are taken
    percent_T = (100 - br_percent) / 100
    percent_NT = br_percent / 100 
    
    data["params"]["branch_prediction"] = "You may assume that all branches are predicted as not taken"
    data["params"]["branch_percent"] = str(br_percent)
    # to implement later, "You may assume that there is no branch prediction"

    if hasForward == 1:
        data["params"]["forward"] = "has forwarding"
    else:
        data["params"]["forward"] = "does not have forwarding"
    

    if selPerformance == 0:
        data["params"]["performance"] = "executing instructions (i.e., number of write-back stages)"
    elif selPerformance == 1:
        data["params"]["performance"] = "stalling (i.e., how many cycles are wasted stalling)"
    else:
        data["params"]["performance"] = "flushing (i.e., how many cycles are wasted flushing)"
 
    data["params"]["s_count"] = ""
    data["params"]["i_count"] = ""
    data["params"]["f_count"] = ""

    #determine body options and inner dependencies
#    body_options = 1
    body_options = random.randint(0,3)
    depend1 = random.randint(0,3) #dependency check, 1 = dependency, 0 = no dependency
    depend2 = random.randint(0,1) #dependency check, 1 = dependency, 0 = no dependency
    x = random.randint(3,5) #select random t register
    body_stalls = 0
    y_stalls = 0
    z_stalls = 0
    body_flushes = 0
    
    if body_options == 0:
        if depend1 <= 2: # 75% chance of dependency
            y = x #create dependency between two instructions
            if hasForward == 0:
                body_stalls += 2
                y_stalls += 2
            else:
                body_stalls += 1
                y_stalls += 1
        else:
            y = random.randint(6,8) #select different random t register
        if depend2 == 1:
            z = 2 #create dependency between two instructions
            if hasForward == 0:
                body_stalls += 2
                z_stalls += 2
        else:
            z = y
        body = "   lw    $t" + str(x) + ", 0($t2)\n" + "   add   $t2, $t" + str(y) + ", $s0\n" + "   sw    $t" + str(z) + ", 0($s1)\n"
        body_instructions = 3 * N
        body_stalls *= N
        data["params"]["s_count"] += "add   $t2, $t" + str(y) + ", $s0 stalled " + str(y_stalls * N) + " cycles\n"
        data["params"]["s_count"] += "sw    $t" + str(z) + ", 0($s1) stalled " + str(z_stalls * N) + " cycles\n"
        data["params"]["i_count"] += "lw    $t" + str(x) + ", 0($t2) executed " + str(N) + " times\n"
        data["params"]["i_count"] += "add   $t2, $t" + str(y) + ", $s0 executed " + str(N) + " times\n"
        data["params"]["i_count"] += "sw    $t" + str(z) + ", 0($s1) executed " + str(N) + " times\n"
        body_flushes = 0
    elif body_options == 1:
        if depend1 <= 2: # 75% chance of dependency
            y = x #create dependency
            if hasForward == 0:
                body_stalls += 2
                y_stalls += 2
            else:
                body_stalls += 1
                y_stalls += 1
        else:
            y = random.randint(6,8) #select different random t register
        body = "   lw    $t" + str(x) + ", 0($t2)\n" + "   beq   $s1, $t" + str(y) + ", end_if\n" + "   add   $t2, $t2, 4\nend_if:\n" + "   sw    $t" + str(x) + ", 0($s0)\n"
        body_instructions = (3 + percent_NT) * N
        data["params"]["i_count"] += "lw    $t" + str(x) + ", 0($t2) executed " + str(N) + " times\n"
        data["params"]["i_count"] += "beq   $s1, $t" + str(y) + ", end_if executed " + str(N) + " times\n"
        data["params"]["i_count"] += "add   $t2, $t2, 4 executed " + str(percent_NT * N) + " times\n"
        data["params"]["i_count"] += "sw    $t" + str(x) + ", 0($s0) executed " + str(N) + " times\n"
        body_stalls *= N
        data["params"]["s_count"] += "beq stalled " + str(y_stalls * N) + " cycles\n"
        body_flushes = 2 * percent_T * N
        data["params"]["f_count"] += "beq caused " + str(2 * percent_T * N) + " cycles to be flushed\n"
    elif body_options == 2:
        if depend1 <= 2: # 75% chance of dependency
            y = x #create dependency
            if hasForward == 0:
                body_stalls += 2
                y_stalls += 2
            else:
                body_stalls += 1
                y_stalls += 1
        else:
            y = random.randint(6,8) #select different random t register
        body = "   lw    $t" + str(x) + ", 0($t2)\n" + "   lw    $s0, 0($t" + str(y) + ")\n"
        if depend2 == 1:
            body = body + "   sw    $s0, 0($t0)\n"
            if hasForward == 0:
                body_stalls += 2
                z_stalls += 2
        else:
            body = body + "   sw    $t0, 0($s0)\n"
            if hasForward == 0:
                body_stalls += 2
                z_stalls += 2
            else:
                body_stalls += 1
                z_stalls += 1
        body_instructions = 3 * N
        data["params"]["i_count"] += "lw    $t" + str(x) + ", 0($t2) executed " + str(N) + " times\n"
        data["params"]["i_count"] += "lw    $s0, 0($t" + str(y) + ") executed " + str(N) + " times\n"
        if depend2 == 1:
            data["params"]["i_count"] += "sw    $s0, 0($t0) executed " + str(N) + " times\n"
        else:
            data["params"]["i_count"] += "sw    $t0, 0($s0) executed " + str(N) + " times\n"
        body_stalls *= N
        data["params"]["s_count"] += "lw    $s0, 0($t" + str(y) + ") stalled " + str(y_stalls * N) + " cycles\n"
        data["params"]["s_count"] += "sw stalled " + str(z_stalls * N) + " cycles\n"
        body_flushes = 0
    else:
        if depend1 <= 2: # 75% chance of dependency
            y = x #create dependency
            if hasForward == 0:
                body_stalls += 2
                y_stalls += 2
            else:
                body_stalls += 1
                y_stalls += 1
        else:
            y = random.randint(6,8) #select different random t register
        body = "   lw    $t" + str(x) + ", 0($t2)\n" + "   beq   $t" + str(y) + ", $s1, else\n" + "   add   $t2, $t2, 4\n   add   $v0, $s1, 0\n   j     end_if\nelse:\n" + "   add   $t2, $t2, 8\n"
        if depend2 == 1:
            body = body + "   sw    $t" + str(y) + ", 0($t2)\nend_if:\n"
            if hasForward == 0:
                body_stalls += (2 * percent_T)
                z_stalls += (2 * percent_T)
        else:
            body = body + "   sw    $t" + str(y) + ", 0($s0)\nend_if:\n"
        body_instructions = (2 + (3 * percent_NT) + (2 * percent_T)) * N
        data["params"]["i_count"] += "lw    $t" + str(x) + ", 0($t2) executed " + str(N) + " times\n"
        data["params"]["i_count"] += "beq   $t" + str(y) + ", $s1, else executed " + str(N) + " times\n"
        data["params"]["i_count"] += "add   $t2, $t2, 4 executed " + str(percent_NT * N) + " times\n"
        data["params"]["i_count"] += "add   $v0, $s1, 0 executed " + str(percent_NT * N) + " times\n"
        data["params"]["i_count"] += "j     end_if executed " + str(percent_NT * N) + " times\n"
        data["params"]["i_count"] += "add   $t2, $t2, 8 executed " + str(percent_T * N) + " times\n"
        if depend2 == 1:
            data["params"]["i_count"] += "sw    $t" + str(y) + ", 0($t2) executed " + str(percent_T * N) + " times\n"
        else:
            data["params"]["i_count"] += "sw    $t" + str(y) + ", 0($s0) executed " + str(percent_T * N) + " times\n"
        body_stalls *= N
        data["params"]["s_count"] += "beq stalled " + str(y_stalls * N) + " cycles\n"
        data["params"]["s_count"] += "sw stalled " + str(z_stalls * N) + " cycles\n"
        body_flushes = ((2 * percent_T) + percent_NT) * N
        data["params"]["f_count"] += "j     end_if caused " + str(percent_NT * N) + " cycles to be flushed\n"
        data["params"]["f_count"] += "beq caused " + str((2 * percent_T) * N) + " cycles to be flushed\n"
       
    data["params"]["code"] = body

        
    # determine the correct answer
    data["correct_answers"]["fill"] = 4
    data["correct_answers"]["instructions"] = body_instructions
    data["correct_answers"]["stalls"] = body_stalls
    data["correct_answers"]["flushes"] = body_flushes
        
    return data