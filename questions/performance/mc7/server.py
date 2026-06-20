import random

def generate(data):

    questions = [
       {"prompt": "Indicate which forms of locality are definitely exhibited for all of the accesses to <code>data</code>:",
        "code": "for (int i = NUM/2 ; i < NUM ; i ++) {\n   data[i] = i;\n}</PRE>", 
            "nTrue": 1, "nFalse": 3, 
        "trueAnswers": ["Spatial Locality"],
            "falseAnswers": ["Temporal Locality", "Both", "Neither"], 
        "explanation": "There is no reuse, but we are accessing adjacent data items."},
       {"prompt": "Indicate which forms of locality are definitely exhibited for all of the accesses to <code>data</code>:",
        "code": "for (int i = 0 ; i < NUM ; i += 16) {\n   data[i] = i;\n}</PRE>", 
            "nTrue": 1, "nFalse": 3, 
        "trueAnswers": ["Neither"],
            "falseAnswers": ["Temporal Locality", "Both", "Spatial Locality"], 
        "explanation": "There is no reuse and the data items accessed are 16 * sizeof(data[0]) bytes apart.  If data is an array of doubles, then these accesses are 128B apart, which would provide no spatial locality for caches with blocks of 64B or smaller."},
       {"prompt": "Indicate which forms of locality are definitely exhibited for all of the accesses to <code>data</code>:",
        "code": "for (data_t *data = data_begin ; data != NULL ; data = data->next) {\n    sum += data->sum;\n}</PRE>", 
            "nTrue": 1, "nFalse": 3, 
        "trueAnswers": ["Neither"],
            "falseAnswers": ["Temporal Locality", "Both", "Spatial Locality"], 
        "explanation": "Data is a linked list, so each element could be very far apart in memory.  If the list is acyclic, there will be no reuse of elements.  If the elements of the list are large, then the fields next and sum could be far apart and not in the same or even adjacent cache lines."},
       {"prompt": "Indicate which forms of locality are definitely exhibited for all of the accesses to <code>data</code>:",
        "code": "for (int i = 1 ; i < 511 ; i ++) {\n   x += data[i] + data[i-1];\n}</PRE>", 
            "nTrue": 1, "nFalse": 3, 
        "trueAnswers": ["Both"],
            "falseAnswers": ["Temporal Locality", "Spatial Locality", "Neither"], 
        "explanation": "<code>data[i]</code> is accessed in both iterations i and i+1, so there is temporal locality.  Also, we're accessing adjacent elements of the array so there is spatial locality."}
        ]

    question = random.choice(questions)

    data['params']['prompt'] = question['prompt']
    data['params']['code'] = question['code']
    data['params']['explanation'] = question.get('explanation')

    correct = random.choice(question['trueAnswers'])
    html_element = f'<pl-multiple-choice answers-name="mcq" weight="1"><pl-answer correct="true">{correct}</pl-answer>'

    for ii in range(question['nFalse']):
        incorrect = question['falseAnswers'][ii]
        html_element += f'<pl-answer correct="false">{incorrect}</pl-answer>'

    html_element += '</pl-multiple-choice>'

    data['params']['element'] = html_element
