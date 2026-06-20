import random

def generate(data):

    questions = [
        {"code": "for (int i = 0 ; i < N - 2 ; i ++) {\n   Z[i+2] = Z[i] + X[i];\n}", "correct": "NV", "explanation": "The iteration distance on the cross-iteration RAW dependence is 2.  With 32b floats our 128b vectors process 4 data items, so this dependence prevents vectorization."},
        {"code": "for (int i = 0 ; i < N - 2 ; i ++) {\n   Z[i+2] = Z[i] + Z[i+2];\n}", "correct": "NV", "explanation": "The iteration distance on the cross-iteration RAW dependence is 2.  With 32b floats our 128b vectors process 4 data items, so this dependence prevents vectorization."},
        {"code": "for (int i = 0 ; i < N - 2 ; i ++) {\n   Z[i] = Z[i+2] + X[i];\n}", "correct": "V", "explanation": "A WAR dependence doesn't preclude vectorization."},
        {"code": "for (int i = 0 ; i < N - 2 ; i ++) {\n   Z[i] = Z[i+2] + Z[i];\n}", "correct": "V", "explanation": "A WAR dependence doesn't preclude vectorization."},
        {"code": "for (int i = 2 ; i < N - 2 ; i ++) {\n   Z[i] = Z[i] + X[i+2] + X[i-2];\n}", "correct": "V", "explanation": "No cross-iteration dependences."}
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
