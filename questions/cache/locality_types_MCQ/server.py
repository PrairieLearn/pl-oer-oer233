import random 
import string
import math

def generate(data): 
    questions = [
        {
            "prompt": '''Indicate which forms of locality are definitely exhibited for all of the accesses to <code>A</code>:<pl-code language="c++">for (int i = 0 ; i < LARGE ; i ++) {\n   dotProd[i] = A[i] * B[i];\n}</pl-code>''',
            "trueAnswers": "Spatial Locality",
            "explanation": "There is no reuse of any element of <code>A</code>, but we are accessing adjacent elements of the array."
        },
        {
            "prompt": '''Indicate which forms of locality are definitely exhibited for all of the accesses to <code>prod</code>:<pl-code language="c++">for (int i = 0 ; i < LARGE ; i += 256) {\n   prod = A[i] * B[i];\n}</pl-code>''', 
            "trueAnswers": "Temporal Locality",
            "explanation": "There is lots of reuse of prod, but it is not an array, so there is no spatial locality."},
        {
            "prompt": '''Indicate which forms of locality are definitely exhibited for all of the accesses to <code>A</code>:<pl-code language="c++">for (int i = 0 ; i < LARGE ; i += 256) {\n   prod = A[i] * B[i];\n}</pl-code>''', 
            "trueAnswers": "Neither",
            "explanation": "There is no reuse of any element of <code>A</code> and the large increment value for i means that accesses lack spatial locality too."},
        {
            "prompt": '''Indicate which forms of locality are definitely exhibited for all of the accesses to <code>dotProd</code>:<pl-code language="c++">for (int i = 0 ; i < LARGE ; i ++) {\n   dotProd[i] = A[i] * B[i];\n}</pl-code>''', 
            "trueAnswers": "Spatial Locality",
            "explanation": "There is no reuse of any element of <code>dotProd</code>, but we are accessing adjacent elements of the array."},
        {
            "prompt": '''Indicate which forms of locality might be exhibited for accesses to <code>avg</code>:<pl-code language="c++">for (int i = 0 ; i < LARGE ; i ++) {\n   avg = avg + data[i];\n}\n avg = avg / LARGE;</pl-code>''', 
            "trueAnswers": "Temporal Locality",
            "explanation": "We are accessing avg many times creating temporal locality"},
        {
            "prompt": '''Indicate which forms of locality might be exhibited for accesses to <code>data</code>:<pl-code language="c++">for (int i = 0 ; i < LARGE ; i ++) {\n   avg = avg + data[i];\n}\n avg = avg / LARGE;</pl-code>''', 
            "trueAnswers": "Spatial Locality",
            "explanation": "There is no reuse of any element of <code>data</code>, but we are accessing adjacent data items."
        }
    ]

    chosen = random.choice(questions)

    data['params']['prompt'] = chosen['prompt']
    data['params']['explanation'] = chosen['explanation']
    
    if chosen['trueAnswers'] == 'Temporal Locality':
        spatial = "false"
        temporal = "true"
        neither = "false"
    elif chosen['trueAnswers'] == 'Spatial Locality':
        spatial = "true"
        temporal = "false"
        neither = "false"
    else:
        spatial = "false"
        temporal = "false"
        neither = "true"

    mcq = f'''
    <pl-multiple-choice answers-name="loc" weight="1" fixed-order="true" hide-letter-keys="true">
      <pl-answer correct="{spatial}">Spatial Locality</pl-answer>
      <pl-answer correct="{temporal}">Temporal Locality</pl-answer>
      <pl-answer correct="false">Both</pl-answer>
      <pl-answer correct="{neither}">Neither</pl-answer>
    </pl-multiple-choice>
    '''

    data['params']['mcq'] = mcq