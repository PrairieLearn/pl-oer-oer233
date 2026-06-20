import random

def generate(data):

    questions = [
       {"prompt": "To get the highest bandwidth accesses to a file on a modern disk drive, the file should be placed:", 
            "nTrue": 1, "nFalse": 2, 
        "trueAnswers": ["On one of the outermost tracks of the disk."],
            "falseAnswers": ["On one of the innermost tracks of the disk.", "It doesn't matter."], 
        "explanation": "The outermost tracks have larger circumferences; by storing data at a constant linear density, we get more bits on the outermost tracks.  Because disks use a constant rotational speed, the outermost tracks give us more bits/time."},
       {"prompt": "For which access pattern does a solid state disk outperform a traditional hard drive by the largest factor?", 
            "nTrue": 1, "nFalse": 3, 
        "trueAnswers": ["Random reads"],
            "falseAnswers": ["Sequential reads", "Sequential writes", "Random writes"],
        "explanation": "Solid state disks are fast at everything but random writes.  Traditional hard drives are only fast at sequential accesses (both reads and writes)."},
       {"prompt": "On a traditional disk, the performance difference between sequential and random access is due to differences in:", 
            "nTrue": 1, "nFalse": 3, 
        "trueAnswers": ["seek time and rotational delay"],
            "falseAnswers": ["seek time", "rotational delay", "neither seek time nor rotational delay"], 
        "explanation": "If doing random accesses, two sectors are likely on both different tracks and at different angles."}
        ]

    question = random.choice(questions)

    data['params']['prompt'] = question['prompt']
    data['params']['explanation'] = question.get('explanation')

    correct = random.choice(question['trueAnswers'])
    html_element = f'<pl-multiple-choice answers-name="mcq" weight="1"><pl-answer correct="true">{correct}</pl-answer>'

    for ii in range(question['nFalse']):
        incorrect = question['falseAnswers'][ii]
        html_element += f'<pl-answer correct="false">{incorrect}</pl-answer>'

    html_element += '</pl-multiple-choice>'

    data['params']['element'] = html_element
