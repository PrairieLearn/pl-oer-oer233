import random

def generate(data):

    questions = [
       {"prompt": "Hard Drives have a higher throughput when accessing random sectors than when accessing sequential sectors.", 
        "answer": False, 
        "explanation": "Hard drives typically have higher throughput accessing sequential sectors because there is no seek time or rotational delay."},
       {"prompt": "On a hard drive, data is stored in a series of concentric rings called sectors.", 
        "answer": False, 
        "explanation": "The concentric rings are called tracks."}, 
       {"prompt": "Hard drives often contain multiple platters with data stored on both sides of the platter.", 
        "answer": True, 
        "explanation": "This is done to increase density without adding much complexity to the disk arm and its controller."}, 
       {"prompt": "On a hard drive, the time to read data is often negligible compared to the time to position the disk head over the part of the disk to be read.", 
        "answer": True, 
        "explanation": "There are typically many many sectors per track, so the data can be read in a fraction of a rotation."}
    ]

    question = random.choice(questions)

    data['params']['prompt'] = question['prompt']
    data['params']['explanation'] = question.get('explanation')

    html_element = f'<pl-multiple-choice answers-name="mcq" weight="1" order="fixed">'

    if question['answer']:
        html_element += '<pl-answer correct="true">True</pl-answer><pl-answer correct="false">False</pl-answer>'
    else:
        html_element += '<pl-answer correct="false">True</pl-answer><pl-answer correct="true">False</pl-answer>'        

    html_element += '</pl-multiple-choice>'

    data['params']['element'] = html_element
