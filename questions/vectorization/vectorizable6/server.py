import random

def generate(data):

    questions = [
        {"code": "for (int i = 1 ; i < N-1 ; i ++) {\n   z = X[i] + Z[i];\n   Z[i] = z + X[i-1] + X[i+1];\n}", "correct": "V", "explanation": "There are no dependences on X, since all of the accesses are reads.  The intra-iteration WAR dependence on Z[i] doesn't prevent vectorization.  By vector expansion of the temporary z, we can eliminate the cross-iteartion WAW and WAR dependences and the intra-iteartion true (RAW) dependence doesn't prevent vectorization."},
        {"code": "for (j = 1 ; j < N ;  j ++) {\n   for (i = j ; i < N ; i ++){\n      Z[i][j] = Z[i-1][j] + (float)1.0;\n   }\n}", "correct": "V", "explanation": "The loops could be inverted so that there isn't a dependence in the inner loop."},
        {"code": "for (j = 1 ; j < N ;  j ++) {\n   for (i = j ; i < N ; i ++){\n      Z[i][j] = Z[i][j-1] + (float)1.0;\n   }\n}", "correct": "V", "explanation": "In the inner loop, there are no dependences."},
        {"code": "for (int i = 0 ; i < N ; i ++) {\n   double zz = 0.0;\n   for (int j = 0 ; j < M ; j ++) {\n     zz += k * Z[i];\n     Z[i] = c * zz;\n   }\n}", "correct": "V", "explanation": "Outer loop is vectorizable.  Same as the Mandlebrot homework problem."}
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
