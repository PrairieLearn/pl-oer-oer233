import random

def generate(data):

    questions = [{"code": "for (int i = 1 ; i < N ; i ++) {\n   Z[i] = Z[i] * Y[i];\n}", "correct": "V", "explanation": "The intra-iteration WAR dependence does not prevent vectorization."},
    {"code": "for (int i = 1 ; i < N ; i ++) {\n   X[i] = X[i-1] + Y[i];\n}", "correct": "NV", "explanation": "The cross-iteration RAW dependence prevents vectorization."},
    {"code": "for (int i = 1 ; i < N ; i ++) {\n   X[i] = Y[i-1] + X[i];\n}", "correct": "V", "explanation": "The intra-iteration WAR dependence does not prevent vectorization."},
    {"code": "for (int i = 1 ; i < N - 1 ; i ++) {\n   X[i] = A*X[i+1];\n}", "correct": "V", "explanation": "The cross-iteration WAR dependence does not prevent vectorization."},
    {"code": "for (int i = 1 ; i < N - 1 ; i ++) {\n   X[i] = Y[i] + A*X[i-1];\n}", "correct": "NV", "explanation": "The cross-iteration RAW dependence prevents vectorization."}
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
