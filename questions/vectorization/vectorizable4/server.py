import random

def generate(data):

    questions = [
        {"code": "for (int i = 0 ; i < N - 2 ; i ++) {\n   Z[i+2] = Z[i] + X[i];\n}", "correct": "NV", "explanation": "The iteration distance on the cross-iteration RAW dependence is 2.  With 32b floats our 128b vectors process 4 data items, so this dependence prevents vectorization."},
        {"code": "for (int i = 1 ; i < N - 1 ; i += 2) {\n   Z[i] = k*(Z[i] - Z[i-1]);\n}", "correct": "V", "explanation": "There are no inter-iteration dependences because i increases by 2 each iteration."},
        {"code": "for (int i = 1 ; i < N - 1 ; i ++) {\n   Z[i] = k*(Z[i] - Z[i-1]);\n}", "correct": "NV", "explanation": "The inter-iteration WAR dependence does not prevent vectorization.  The cross iteration true (RAW) dependence does."}
    ]

    question = random.choice(questions)

    data['params']['code'] = question['code']
    data['params']['explanation'] = question.get('explanation')

    correct = question['correct']
    html_element = f'<pl-multiple-choice answers-name="mcq" weight="1"><pl-answer correct="true">{correct}</pl-answer>'

    html_element = '<pl-multiple-choice answers-name="mcq" weight="1" order="fixed">'
    if correct == 'V':
        html_element += '<pl-answer correct="true">Vectorizable</pl-answer><pl-answer correct="false">Not vectorizable</pl-answer></pl-multiple-choice>'
    else:
        html_element += '<pl-answer correct="false">Vectorizable</pl-answer><pl-answer correct="true">Not vectorizable</pl-answer></pl-multiple-choice>'

    data['params']['element'] = html_element
