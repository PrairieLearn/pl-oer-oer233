import random

def generate(data):

    questions = [
        {"code": "for (int i = 1 ; i < N ; i ++) {\n   Z[i] = X[i-1] + Z[i];\n   X[i] = Z[i] + Y[i] * W[i];\n}", "correct": "NV", "explanation": "There is a RAW dependence within the iteration from the first statement to the second through Z[i].  There is a cross-iteration dependence from the second instruction to the first instruction of the next iteration through X[i]."},
        {"code": "for (int i = 1 ; i < N ; i ++) {\n   X[i] = Z[i-1] + Y[i] * W[i];\n   Z[i] = Z[i+1] + X[i];\n}", "correct": "NV", "explanation": "There is a RAW dependence within the iteration from the first statement to the second through X[i].  There is a cross-iteration dependence from the second instruction to the first instruction of the next iteration through Z[i]."},
        {"code": "for (int i = 1 ; i < N - 1 ; i ++) {\n   X[i] = Z[i] + Y[i] * W[i];\n   Z[i+1] = Z[i+1] + X[i];\n}", "correct": "NV", "explanation": "There is a RAW dependence within the iteration from the first statement to the second through X[i].  There is a cross-iteration dependence from the second instruction to the first instruction of the next iteration through Z[i+1]."},
        {"code": "for (int i = 1 ; i < N ; i ++) {\n   X[i] = Z[i] + Y[i] * W[i];\n   Z[i] = Z[i+1] + X[i];\n}", "correct": "V", "explanation": "There is a RAW dependence within the iteration from the first statement to the second through X[i].  The first statement, however, is not dependant on anything, so loop fission can be performed to enable vectorization of each statement independantly."}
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
