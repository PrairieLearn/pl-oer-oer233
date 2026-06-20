import random

def generate(data):

    questions = [
        {"code": "for (int i = 0 ; i < N - 16 ; i ++) {\n   Z[i+16] = Z[i] + Z[i%16];\n}", "correct": "V", "explanation": "The iteration distance on the cross-iteration RAW dependence is 16.  With 32b floats our 128b vectors process 4 data items so this dependence doesn't prevent vectorization."},
        {"code": "for (int i = 0 ; i < N - 4 ; i ++) {\n   Z[i+4] = Z[i] + X[i];\n}", "correct": "V", "explanation": "The iteration distance on the cross-iteration RAW dependence is 4.  With 32b floats our 128b vectors process 4 data items, so this dependence doesn't prevent vectorization."},
        {"code": "for (int i = 0 ; i < N - 4 ; i ++) {\n   Z[i] = Z[i+4] + X[i];\n}", "correct": "V", "explanation": "A WAR dependence doesn't preclude vectorization."},
        {"code": "for (int i = 0 ; i < N - 16 ; i ++) {\n   Z[i] = Z[i+16] + Z[i];\n}", "correct": "V", "explanation": "A WAR dependence doesn't preclude vectorization."}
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
