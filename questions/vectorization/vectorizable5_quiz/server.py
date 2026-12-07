import random

def generate(data):

    questions = [
        {"code": "for (int i = 0 ; i < N ; i ++) {\n   Z[i] = X[i] + Y[i];\n   W[i] = Z[i] + k; \n}", "correct": "V", "explanation": "The only dependence is a intra-iteration RAW dependence, which does not prevent vectorization."},
        {"code": "for (int i = 1 ; i < N ; i ++) {\n   Z[i] = X[i] + Y[i];\n   W[i] = Z[i+1] + k;\n}", "correct": "V", "explanation": "The cross-iteration WAR dependence does not prevent vectorization if you reverse the order of the statements; you can do all the reads of a[*] before any of the writes to a[*]."},
        {"code": "for (int i = 0 ; i < N-1 ; i ++) {\n   Z[i] += X[i] * Y[i];\n   Z[i+1] = W[i+2] * 20;\n}", "correct": "V", "explanation": "The cross-iteration RAW and WAW dependence don't prevent vectorization if you swap the order of the statements."},
        {"code": "for (int i = 1 ; i < N ; i ++) {\n   Z[i] = X[i] + Y[i];\n   W[i] = Z[i-1] + k;\n}", "correct": "V", "explanation": "The forward cross-iteration true (RAW) dependence on Z[*] doesn't prevent vectorization, because we can do all of the 1st statement executions before any of the 2nd statement."}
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
