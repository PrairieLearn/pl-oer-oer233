import random
import json
import generate_black_box

def file(data):
    if data['filename']=='blackbox.v':
        return data['params']['blackbox']


def generate(data):
    seed = ''.join(random.sample(list('abcdefghijklmnopqrstuvwxyz'), 10))
    circuit_obj = generate_black_box.build_funky_nasty_circuit(seed)

    data['params']['blackbox'] = circuit_obj['verilog']

    answers = circuit_obj['solution']

    literals = circuit_obj['terminals']
    for i in range(2):
        for j in range(2):
            for k in range(2):
                index = 4 * i + 2 * j + 1 * k
                data['params'][f'name{index}'] = f"{literals[0]}={i} {literals[1]}={j} {literals[2]}={k}"

    data["correct_answers"]["truth"] = "[" + ",".join(["%s" % (val) for i,val in enumerate(answers)]) + "]"

    data['params']['variable1'] = literals[0]
    data['params']['variable2'] = literals[1]
    data['params']['variable3'] = literals[2]

    data["params"]["_workspace_files"] = [
        {"name": "blackbox.v", "contents": data['params']['blackbox']}
    ]
    
    return data



def array_from_select_set(length, selected):
    arr = [0] * length
    for char in selected:
        arr[ord(char) - 97] = 1
    return arr
    

