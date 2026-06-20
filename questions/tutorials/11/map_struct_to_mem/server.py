import random
import string
import math

def generate(data):

    '''
    <tr>
        <td>{{params.address0}}</td>
        <td>
        <pl-string-embed answers_name="R0_final" display="inline" placeholder="0x00" remove-leading-trailing="true" ignore-case="true"/></pl-string-embed>
        </td>
    </tr>
    '''
    available_types = {"int":4, "float":4, "char":1, "double":8, "long long":8, "short":2, "char*":4, "double*":4, "long long*":4, "short*":4}
    answers = []
    data['params']['struct'] = "struct mystruct {\n"
    is_array = [True, False, False, False]
    longest_type_bytes = 1
    random.shuffle(is_array)
    for i in range(4):
        v = chr(ord('a') + i)
        chosen_type = random.choice(list(available_types)+["int", "float", "char","char","char","short","short"]) # adding repeeated types to increase probablity
        type_bytes = available_types[chosen_type]
        longest_type_bytes = max(longest_type_bytes, type_bytes)
        mod = len(answers) % type_bytes
        if mod != 0:
            answers += ["P"] * (type_bytes - mod)
        assert(len(answers) % type_bytes == 0)
        array = ""
        count = 1
        if is_array[i] and type_bytes != 8: # make array except long type
            if type_bytes <= 2:
                count = random.randint(2, 4)
            elif type_bytes == 4:
                count = 2
            array = f"[{count}]"
            for index in range(count):
                answers += [f"{v}[{index}]"] * type_bytes
        else:
            answers += [v] * type_bytes
        data['params']['struct'] += f"\t{chosen_type} {v}{array};\n"
    data['params']['struct'] += "};"
    if len(answers) % longest_type_bytes != 0:
        answers += ["P"] * (longest_type_bytes - len(answers) % longest_type_bytes)
    if len(answers) < 32:
        answers += ["X"] * (32 - len(answers))
        
    table = ""
    for row in range(4):
        table += "<tr style=\"border: none;\">"
        nums = ["<th>"+(str(n) if (n % 8 == 0 or n % 8 == 7) else " ")+"</th>" for n in range(row * 8, 8+row * 8)]
        table += "".join(nums) + "</tr>"
        table += "<tr style=\"border: 1px solid black;\">"
        for i in range(row * 8, 8+row * 8):
            table += '<td style=\"border: 1px solid black;\"><pl-string-embed answers_name="data' + str(i) + '" display="inline" remove-leading-trailing="true" ignore-case="true" show-help-text="false" placeholder="X" size="40"/></pl-string-embed></td>'
        table += "</tr>"
    data['params']['table'] = table
    data['params']['answers_test'] = str(answers)
    for i in range(32):
        data["correct_answers"]["data"+str(i)] = answers[i]
    return data